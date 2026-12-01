
from odoo import fields,models,api, _
from datetime import datetime, time
from collections import defaultdict
import xlwt
import io

class TeStockRotationWizard(models.TransientModel):
    _name = 'te.stock.rotation.wizard'
    _description = 'Stock Rotation Report Wizard'


    sheet_status = fields.Selection([
          ('one_sheet', 'Single Sheet'),
	        ('per_sheet', 'Multiple Sheet'),
	    ], string='Print Warehouse On :', default='one_sheet')
    show_grid = fields.Selection([
	        ('no', 'No'),
          ('yes', 'Yes'),
	    ], string='Show Grid ?', default='no')
    date_from = fields.Date(string="Start Date", required=True)
    date_to = fields.Date(string="End Date", required=True)
    warehouse_ids = fields.Many2many('stock.warehouse', string='Warehouse')
    categ_ids = fields.Many2many('product.category', string='Product Category')
    product_ids = fields.Many2many('product.product', string='Products')

    def print_stock_card_report(self):
        MainDict = {}
        startdate = self.date_from
        enddate = self.date_to
        self.env.cr.execute("""
            select id
            from stock_move
            where state = 'done' AND
                date >= %s AND date <= %s""",
            (str(startdate) + ' 00:00:00', str(enddate) + ' 23:59:59'))
        StockMovesLines = [stockmove[0] for stockmove in self.env.cr.fetchall()]
        domain = [('id', 'in', StockMovesLines)]

        #Products Part
        product_ids = self.product_ids.ids
        if not product_ids:
            self.env.cr.execute("""SELECT id FROM product_product""")
            product_ids = [x[0] for x in self.env.cr.fetchall()]
        if product_ids:
            domain.append(('product_id', 'in', product_ids))

        #Warehouse Part
        warehouse_ids = self.warehouse_ids.ids
        if not warehouse_ids:
            self.env.cr.execute("""SELECT id FROM stock_warehouse""")
            warehouse_ids = [x[0] for x in self.env.cr.fetchall()]
        if warehouse_ids:
            domain.append(('warehouse_id', 'in', warehouse_ids))

        #Product Category Part
        categ_ids = self.categ_ids.ids
        if not categ_ids:
            self.env.cr.execute("""SELECT id FROM product_category""")
            categ_ids = [x[0] for x in self.env.cr.fetchall()]
        if categ_ids:
            domain.append(('product_id.categ_id', 'in', categ_ids))

        moves = self.env['stock.move'].search(domain)
        if moves:
            self.env.cr.execute("""
                SELECT sm.product_id, pt.name as product, pc.id as categ_id, pc.name as prodcat,
                    sm.warehouse_id as wh_id, sw.name as whname,
                    SUM(CASE WHEN spt.code = 'outgoing' THEN sm.product_uom_qty ELSE 0 END) as out_qty,
                    SUM(CASE WHEN spt.code = 'incoming' THEN sm.product_uom_qty ELSE 0 END) as in_qty,
                    SUM(CASE WHEN spt.code = 'internal' THEN sm.product_uom_qty ELSE 0 END) as int_qty
                FROM
                    stock_move as sm
                JOIN
                    product_product AS pp ON pp.id = sm.product_id
                JOIN
                    product_template AS pt ON pt.id = pp.product_tmpl_id
                JOIN
                    product_category AS pc ON pc.id = pt.categ_id
                JOIN
                    stock_warehouse AS sw ON sw.id = sm.warehouse_id
                JOIN
                    stock_picking_type AS spt ON spt.id = sm.picking_type_id
                WHERE
                    sm.id IN %s
                GROUP BY
                    sm.product_id, pt.name, pc.id, pc.name, sm.warehouse_id, sw.name
            """,(tuple(moves.ids),))
            movedata = self.env.cr.dictfetchall()
            productobj = self.env['product.product']
            for stmove in movedata:
                self.env.cr.execute("""
                    SELECT count(*)
                    FROM purchase_order_line
                    WHERE create_date >= %s AND create_date <= %s AND product_id = %s""",
                    (str(startdate) + ' 00:00:00', str(enddate) + ' 23:59:59', stmove['product_id']))
                pocount = self.env.cr.fetchone()

                self.env.cr.execute("""
                    SELECT Cast(max(create_date) AS DATE)
                    FROM purchase_order_line
                    WHERE create_date >= %s AND create_date <= %s AND product_id = %s""",
                    (str(startdate) + ' 00:00:00', str(enddate) + ' 23:59:59', stmove['product_id']))
                lastpodate = self.env.cr.fetchone()

                self.env.cr.execute("""
                    SELECT count(*)
                    FROM sale_order_line
                    WHERE create_date >= %s AND create_date <= %s AND product_id = %s AND state != 'cancel'""",
                    (str(startdate) + ' 00:00:00', str(enddate) + ' 23:59:59', stmove['product_id']))
                socount = self.env.cr.fetchone()

                self.env.cr.execute("""
                    SELECT Cast(max(create_date) AS DATE)
                    FROM sale_order_line
                    WHERE create_date >= %s AND create_date <= %s AND product_id = %s AND state != 'cancel'""",
                    (str(startdate) + ' 00:00:00', str(enddate) + ' 23:59:59', stmove['product_id']))
                lastsodate = self.env.cr.fetchone()

                stmove.update({
                    'opening': productobj.browse(stmove['product_id']).with_context({'to_date':startdate, 'warehouse': stmove['wh_id']}).qty_available,
                    'last_sale': lastsodate[0] if lastsodate else '',
                    'sale_count': socount[0] if socount else 0,
                    'last_purchase': lastpodate[0] if lastpodate else '',
                    'purchase_count': pocount[0] if pocount else 0,
                    'cost_price': productobj.browse(stmove['product_id']).standard_price,
                    'sale_price': productobj.browse(stmove['product_id']).lst_price,
                    'reference': productobj.browse(stmove['product_id']).default_code or '',
                    'ending': productobj.browse(stmove['product_id']).with_context({'to_date':enddate, 'warehouse': stmove['wh_id']}).qty_available,
                })
            for sm in movedata:
                MainDict.setdefault(sm.get('whname'),{}).setdefault(sm.get('prodcat'),[])
                lastsale = sm.get('last_sale').strftime('%d %b %Y') if sm.get('last_sale') is not None else ''
                lastpurchase = sm.get('last_purchase').strftime('%d %b %Y') if sm.get('last_purchase') is not None else ''
                MainDict[sm.get('whname')][sm.get('prodcat')].append({
                                                'product_id': sm.get('product_id'),
                                                'product': sm.get('product') or '',
                                                'reference': sm.get('reference'),
                                                'cost_price': sm.get('cost_price'),
                                                'sale_price': sm.get('sale_price'),
                                                'opening': sm.get('opening'),
                                                'out_qty': sm.get('out_qty'),
                                                'in_qty': sm.get('in_qty'),
                                                'int_qty': sm.get('int_qty'),
                                                'purchase_count': sm.get('purchase_count'),
                                                'last_purchase': lastpurchase,
                                                'sale_count': sm.get('sale_count'),
                                                'last_sale': lastsale,
                                                'ending': sm.get('ending'),
                                            })
        import base64
        filename = 'StockRotation.xls'
        start = startdate.strftime('%d %b, %Y')
        end = enddate.strftime('%d %b, %Y')
        form_name = 'Sales Detail Between ' + str(start) + ' to ' + str(end)
        workbook = xlwt.Workbook()
        style = xlwt.XFStyle()
        tall_style = xlwt.easyxf('font:height 720;')

        font = xlwt.Font()
        font.name = 'Times New Roman'
        font.bold = True
        font.height = 250
        style.font = font
        xlwt.add_palette_colour("custom_colour", 0x21)
        workbook.set_colour_RGB(0x21, 105, 105, 105)

        xlwt.add_palette_colour("dark_blue", 0x3A)
        workbook.set_colour_RGB(0x3A, 0,0,139)  

        xlwt.add_palette_colour("gainsboro", 0x15)
        workbook.set_colour_RGB(0x15,205,205,205)  

        styleheader = xlwt.easyxf('font: bold 1, colour black, height 320; align: vert centre, horiz centre;')
        styleheaderwh = xlwt.easyxf('font: bold 1, colour black, height 230; align: vert centre, horiz centre;')      
        stylecategory = xlwt.easyxf('font: bold 1, colour black, height 230; align: vert centre, horiz left;')      
        stylecolumns = xlwt.easyxf('font: bold 1, colour black, height 230; \
                                      pattern: pattern solid, fore_colour white; \
                                      align: vert centre, horiz centre; \
                                      borders: top_color black, bottom_color black, right_color black, left_color black,\
                              left thin, right thin, top thin, bottom thin;')
        withborderwithoutbold = xlwt.easyxf('font: bold 0, colour black, height 200; \
                                      pattern: pattern solid, fore_colour white; \
                                      align: vert centre, horiz centre; \
                                      borders: top_color black, bottom_color black, right_color black, left_color black,\
                              left thin, right thin, top thin, bottom thin;')
        withborderwithoutboldleft = xlwt.easyxf('font: bold 0, colour black, height 200; \
                                      pattern: pattern solid, fore_colour white; \
                                      align: vert centre, horiz left; \
                                      borders: top_color black, bottom_color black, right_color black, left_color black,\
                              left thin, right thin, top thin, bottom thin;')
        dateheader = xlwt.easyxf('font: bold 1, colour black, height 250; align: vert centre, horiz centre;')
        if self.sheet_status == 'one_sheet':
            worksheet = workbook.add_sheet("Stock Rotation Report Excel", cell_overwrite_ok=True)
            if self.show_grid == 'no':
                worksheet.show_grid = False
            else:
                worksheet.show_grid = True
            zero_col = worksheet.col(0)
            zero_col.width = 236 * 15
            first_col = worksheet.col(1)
            first_col.width = 236 * 30
            second_col = worksheet.col(2)
            second_col.width = 236 * 20
            third_col = worksheet.col(3)
            third_col.width = 236 * 15
            fourth_col = worksheet.col(4)
            fourth_col.width = 236 * 15
            fifth_col = worksheet.col(5)
            fifth_col.width = 236 * 15
            sixth_col = worksheet.col(6)
            sixth_col.width = 236 * 15
            seventh_col = worksheet.col(7)
            seventh_col.width = 236 * 15
            eigth_col = worksheet.col(8)
            eigth_col.width = 236 * 15
            ninth_col = worksheet.col(9)
            ninth_col.width = 236 * 20
            ten_col = worksheet.col(10)
            ten_col.width = 236 * 20
            elevan_col = worksheet.col(11)
            elevan_col.width = 236 * 15
            twelve = worksheet.col(12)
            twelve.width = 236 * 17
            #HEADER
            worksheet.row(4).height_mismatch = True
            worksheet.row(4).height = 360
            
            worksheet.write_merge(0, 1, 4, 7, ' Stock Rotation / Stock Movement',styleheader)
            headerstring = 'From : ' + str(self.date_from.strftime('%d %b %Y') or '') + ' To : ' + str(self.date_to.strftime('%d %b %Y') or '')
            worksheet.write_merge(3, 3, 4, 7, headerstring ,dateheader)
            
            row = 6
            worksheet.write(row, 0, 'Product ID', stylecolumns)
            worksheet.write(row, 1, 'Product Name', stylecolumns)
            worksheet.write(row, 2, 'Product Code', stylecolumns)
            worksheet.write(row, 3, 'Cost Price', stylecolumns)
            worksheet.write(row, 4, 'Sale Price', stylecolumns)
            worksheet.write(row, 5, 'Opening', stylecolumns)
            worksheet.write(row, 6, 'Outgoing', stylecolumns)
            worksheet.write(row, 7, 'Incoming', stylecolumns)
            worksheet.write(row, 8, 'Internal', stylecolumns)
            worksheet.write(row, 9, 'Purchase Count', stylecolumns)
            worksheet.write(row, 10, 'Last Purchase On', stylecolumns)
            worksheet.write(row, 11, 'Sale Count', stylecolumns)
            worksheet.write(row, 12, 'Last Sale On', stylecolumns)
            worksheet.write(row, 13, 'Closing', stylecolumns)
            row = 8
            
            for whname in MainDict:
                worksheet.write_merge(row, row, 5, 8, 'Warehouse : '+str(whname), styleheaderwh)
                row += 1
                for prodcat in MainDict[whname]:
                    row += 1
                    worksheet.write_merge(row, row, 0, 1, 'Category: '+ str(prodcat),stylecategory)
                    for line in MainDict[whname][prodcat]:
                        row += 1
                        worksheet.write(row, 0, line.get('product_id'),withborderwithoutbold)
                        worksheet.write(row, 1, line.get('product'),withborderwithoutboldleft)
                        worksheet.write(row, 2, line.get('reference'),withborderwithoutboldleft)
                        worksheet.write(row, 3, line.get('cost_price'),withborderwithoutbold)
                        worksheet.write(row, 4, line.get('sale_price'),withborderwithoutbold)
                        worksheet.write(row, 5, line.get('opening'),withborderwithoutbold)
                        worksheet.write(row, 6, line.get('out_qty'),withborderwithoutbold)
                        worksheet.write(row, 7, line.get('in_qty'),withborderwithoutbold)
                        worksheet.write(row, 8, line.get('int_qty'),withborderwithoutbold)
                        worksheet.write(row, 9, line.get('purchase_count'),withborderwithoutbold)
                        worksheet.write(row, 10, line.get('last_purchase'),withborderwithoutbold)
                        worksheet.write(row, 11, line.get('sale_count'),withborderwithoutbold)
                        worksheet.write(row, 12, line.get('last_sale'),withborderwithoutbold)
                        worksheet.write(row, 13, line.get('ending'),withborderwithoutbold)
                row += 2
        else:
            for whname in MainDict:
                worksheet = workbook.add_sheet(whname, cell_overwrite_ok=True)
                if self.show_grid == 'no':
                    worksheet.show_grid = False
                else:
                    worksheet.show_grid = True
                zero_col = worksheet.col(0)
                zero_col.width = 236 * 15
                first_col = worksheet.col(1)
                first_col.width = 236 * 30
                second_col = worksheet.col(2)
                second_col.width = 236 * 20
                third_col = worksheet.col(3)
                third_col.width = 236 * 15
                fourth_col = worksheet.col(4)
                fourth_col.width = 236 * 15
                fifth_col = worksheet.col(5)
                fifth_col.width = 236 * 15
                sixth_col = worksheet.col(6)
                sixth_col.width = 236 * 15
                seventh_col = worksheet.col(7)
                seventh_col.width = 236 * 15
                eigth_col = worksheet.col(8)
                eigth_col.width = 236 * 15
                ninth_col = worksheet.col(9)
                ninth_col.width = 236 * 20
                ten_col = worksheet.col(10)
                ten_col.width = 236 * 20
                elevan_col = worksheet.col(11)
                elevan_col.width = 236 * 15
                twelve = worksheet.col(12)
                twelve.width = 236 * 17
                #HEADER
                worksheet.row(4).height_mismatch = True
                worksheet.row(4).height = 360
                
                worksheet.write_merge(0, 1, 4, 7, ' Stock Rotation / Stock Movement',styleheader)
                #worksheet.write_merge(2, 2, 2, 5, companyname,general)
                headerstring = 'From : ' + str(self.date_from.strftime('%d %b %Y') or '') + ' To : ' + str(self.date_to.strftime('%d %b %Y') or '')
                worksheet.write_merge(3, 3, 4, 7, headerstring ,dateheader)
                
                row = 6
                worksheet.write(row, 0, 'Product ID', stylecolumns)
                worksheet.write(row, 1, 'Product Name', stylecolumns)
                worksheet.write(row, 2, 'Product Code', stylecolumns)
                worksheet.write(row, 3, 'Cost Price', stylecolumns)
                worksheet.write(row, 4, 'Sale Price', stylecolumns)
                worksheet.write(row, 5, 'Opening', stylecolumns)
                worksheet.write(row, 6, 'Outgoing', stylecolumns)
                worksheet.write(row, 7, 'Incoming', stylecolumns)
                worksheet.write(row, 8, 'Internal', stylecolumns)
                worksheet.write(row, 9, 'Purchase Count', stylecolumns)
                worksheet.write(row, 10, 'Last Purchase On', stylecolumns)
                worksheet.write(row, 11, 'Sale Count', stylecolumns)
                worksheet.write(row, 12, 'Last Sale On', stylecolumns)
                worksheet.write(row, 13, 'Ending', stylecolumns)
                row = 8
                
                worksheet.write_merge(row, row, 5, 8, 'Warehouse : '+str(whname), styleheaderwh)
                row += 1
                for prodcat in MainDict[whname]:
                    row += 1
                    worksheet.write_merge(row, row, 0, 1, 'Category: '+ str(prodcat),stylecategory)
                    for line in MainDict[whname][prodcat]:
                        row += 1
                        worksheet.write(row, 0, line.get('product_id'),withborderwithoutbold)
                        worksheet.write(row, 1, line.get('product'),withborderwithoutboldleft)
                        worksheet.write(row, 2, line.get('reference'),withborderwithoutboldleft)
                        worksheet.write(row, 3, line.get('cost_price'),withborderwithoutbold)
                        worksheet.write(row, 4, line.get('sale_price'),withborderwithoutbold)
                        worksheet.write(row, 5, line.get('opening'),withborderwithoutbold)
                        worksheet.write(row, 6, line.get('out_qty'),withborderwithoutbold)
                        worksheet.write(row, 7, line.get('in_qty'),withborderwithoutbold)
                        worksheet.write(row, 8, line.get('int_qty'),withborderwithoutbold)
                        worksheet.write(row, 9, line.get('purchase_count'),withborderwithoutbold)
                        worksheet.write(row, 10, line.get('last_purchase'),withborderwithoutbold)
                        worksheet.write(row, 11, line.get('sale_count'),withborderwithoutbold)
                        worksheet.write(row, 12, line.get('last_sale'),withborderwithoutbold)
                        worksheet.write(row, 13, line.get('ending'),withborderwithoutbold)
                row += 2

        buffer = io.BytesIO()
        workbook.save(buffer)
        export_id = self.env['stock.rotation.report.excel'].create(
                        {'excel_file': base64.encodebytes(buffer.getvalue()), 'file_name': filename})
        buffer.close()
    
        return {
            'name': 'Stock Rotation Report',
            'view_mode': 'form',
            'res_id': export_id.id,
            'res_model': 'stock.rotation.report.excel',
            'view_mode': 'form',
            'type': 'ir.actions.act_window',
            'target': 'new',
        }

class stock_rotation_report_excel(models.TransientModel):
    _name= "stock.rotation.report.excel"
    _description = "Stock Rotation Report"

    excel_file = fields.Binary('Stock Rotation Excel Report')
    file_name = fields.Char('File', size=64)
