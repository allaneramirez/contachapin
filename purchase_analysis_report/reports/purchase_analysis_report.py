from odoo import models
from datetime import datetime, timedelta


class StockReportXls(models.AbstractModel):
    _name = 'report.purchase_analysis_report.purchase_analysis_report_xls'
    _inherit = 'report.report_xlsx.abstract'
    _description = "Purchase Analysis Report"

    def generate_xlsx_report(self, workbook, data, lines):
        sheet = workbook.add_worksheet("Report")
        row = 0
        header_format_main = workbook.add_format(
            {'font_size': 11, 'bold': True, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True, })
        header_format = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True })
        header_format_product_inf = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True,
             'bg_color': '#b19af5'})
        header_format_product_purchase = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True,
             'bg_color': '#CCE6EF'})
        header_format_product_mrp = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True,
             'bg_color': '#ACD6A6'})
        header_format_month_year = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True,
             'bg_color': '#DBB4B4'})
        header_format_month_year_final = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True,
             'bg_color': '#DBB4B4', 'bold': True})
        header_format_last_sale = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True,
             'bg_color': '#fad3ac'})
        header_format_margin = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True,
             'bg_color': '#b2def7'})
        header_format_inventory = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True,
             'bg_color': '#d4fac8'})

        header_format_generic = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True,
             })

        format = workbook.add_format({'font_size': 11, 'align': 'vcenter'})
        format_1 = workbook.add_format({'font_size': 11, 'align': 'vcenter', 'border': 0})
        format_number = workbook.add_format({'font_size': 11, 'align': 'right', 'border': 0, 'num_format': '#,##0.00'})
        format_date = workbook.add_format({'font_size': 11, 'align': 'center', 'border': 0, 'num_format': 'dd/mm/yyyy'})

        sheet.set_column('A:A', 12)
        sheet.set_column('B:B', 12)
        sheet.set_column('D:D', 10)
        sheet.set_column('E:E', 15)
        sheet.set_column('F:F', 20)
        sheet.set_column('G:G', 15)
        sheet.set_column('H:H', 11)
        sheet.set_column('I:I', 11)
        sheet.set_column('J:J', 11)
        sheet.set_column('K:K', 11)
        sheet.set_column('L:L', 11)

        sheet.set_column('M:M', 13)
        sheet.set_column('N:N', 13)
        sheet.set_column('O:O', 13)
        sheet.set_column('P:P', 13)
        sheet.set_column('Q:Q', 11)

        sheet.set_column('R:R', 11)
        sheet.set_column('S:S', 11)
        sheet.set_column('T:T', 11)
        sheet.set_column('U:U', 11)
        sheet.set_column('V:V', 11)
        sheet.set_column('W:W', 11)
        sheet.set_column('X:X', 11)
        sheet.set_column('Y:Y', 11)
        sheet.set_row(7, 50)

        sheet.write(1, 0, 'Rango de datos de análisis de ventas', format)
        sheet.write(2, 0, 'Desde la fecha:', format)
        dias_abastecer = int(data.get('dias_abastecer'))
        from_date = datetime.strptime(str(data.get('from_date')), "%Y-%m-%d").date()
        to_date = datetime.strptime(str(data.get('to_date')), "%Y-%m-%d").date()
        diferencia_fechas = to_date - from_date
        dias_de_diferencia = diferencia_fechas.days
        if from_date:
            sheet.write(2, 1, from_date.strftime('%d/%m/%Y'), format_date)
        sheet.write(3, 0, 'Hasta la fecha:', format)
        if to_date:
            sheet.write(3, 1, to_date.strftime('%d/%m/%Y'), format_date)
        sheet.merge_range('A7:J7', 'INF. DEL PRODUCTO ', header_format_main)
        sheet.merge_range('K7:S7', 'INF. DE COMPRA (mas reciente) ', header_format_main)
        sheet.merge_range('T7:Z7', 'INF. DE FABRICACIÓN (mas reciente)', header_format_main)

        sheet.write('A8', 'Código ', header_format_product_inf)
        sheet.write('B8', 'Nombre de Categoria ', header_format_product_inf)
        sheet.write('C8', 'Producto', header_format_product_inf)
        sheet.write('D8', 'Código de barras', header_format_product_inf)
        sheet.write('E8', 'ISBN', header_format_product_inf)
        sheet.write('F8', 'Autor', header_format_product_inf)
        sheet.write('G8', 'Dimensiones', header_format_product_inf)
        sheet.write('H8', 'Estado', header_format_product_inf)
        sheet.write('I8', 'Precio de venta', header_format_product_inf)
        sheet.write('J8', 'Precio de costo', header_format_product_inf)

        sheet.write('K8', 'Fecha de Compra', header_format_product_purchase)
        sheet.write('L8', 'No. de Orden de Compra', header_format_product_purchase)
        sheet.write('M8', 'Cant. comprada', header_format_product_purchase)
        sheet.write('N8', 'P/Uni Quetzales', header_format_product_purchase)
        sheet.write('O8', 'P/Uni Moneda de Compra', header_format_product_purchase)
        sheet.write('P8', 'Importe de compra', header_format_product_purchase)
        sheet.write('Q8', 'Proveedor por defecto', header_format_product_purchase)
        sheet.write('R8', 'Días de espera en compra', header_format_product_purchase)
        sheet.write('S8', 'Historial de Compras', header_format_product_purchase)

        sheet.write('T8', 'No. de orden de Fabricación', header_format_product_mrp)
        sheet.write('U8', 'Fecha de Fabricación', header_format_product_mrp)
        sheet.write('V8', 'Cant. de Fabricación', header_format_product_mrp)
        sheet.write('W8', 'Costo Unitario de Fabricación', header_format_product_mrp)
        sheet.write('X8', 'Monto de Fabricación', header_format_product_mrp)
        sheet.write('Y8', 'Días de Fabricación', header_format_product_mrp)
        sheet.write('Z8', 'Historial de Fabricación', header_format_product_mrp)
        y = 7
        product_list = []
        # product search between selected date
        if not data.get('product_id') and not data.get('product_categ_id') and not data.get(
                'default_code') and not data.get('supplier_name'):
            product_id = self.env['product.product'].search([('type', 'not in', ['service'])])

        # product based search
        if data.get('product_id'):
            product_id = self.env['product.product'].search([('id', '=', data.get('product_id'))])

        # product category based search
        if data.get('product_categ_id'):
            product_id = self.env['product.product'].search([('categ_id', '=', data.get('product_categ_id'))])

        if data.get('default_code'):
            product_id = self.env['product.product'].search([('default_code', 'ilike', data.get('default_code'))])
        # product seller based search
        if data.get('supplier_id'):
            supplier_name = self.env['product.supplierinfo'].search([('id', '=', data.get('supplier_id'))])
            print(supplier_name.name.name, "nameeee")
            product_id = self.env['product.product'].search([('seller_ids.name.name', 'ilike', supplier_name.name.name)])

        if product_id:
            for product in product_id:
                sales_lines = self.env['sale.order.line'].search([('product_id', '=', product.id)])
                final_sales_total = 0
                final_product_total = 0
                final_dict = {}
                p_sub = 0
                p_unit = 0
                p_uom_qty = 0
                purchase_p_quantity = 0
                purchase_p_unit_price = 0
                purchase_company_p_unit_price = 0
                mrp_product_qty = 0
                sale_scheduled_date = ' '
                mrp_date = datetime.today().strftime('%Y-%m-%d %H:%M:%S')
                purchase_date_planned = datetime.today().strftime('%Y-%m-%d %H:%M:%S')
                order_reference = ''
                purchase_history = ''
                mrp_history = ''
                mrp_reference = ' '
                reference_order_sale = ' '
                product_purchase_total = 0
                amount_purchase_total = 0
                qty = 0
                if product:
                    if data.get('from_date') and data.get('to_date'):
                        sales_lines = self.env['sale.order.line'].search([('product_id', '=', product.id)])
                        purchase_lines = self.env['purchase.order.line'].search([('product_id', '=', product.id)],
                                                                                order='date_planned ASC')
                        mrp_id = self.env['mrp.production'].search([('product_id', '=', product.id)],
                                                                  order='date_planned_start ASC')

                        if mrp_id:
                            recent_date_mpr = datetime(year=1, month=1, day=1)
                            for mrp in mrp_id:
                                if str(mrp.date_planned_start) >= data.get('from_date') and str(
                                                mrp.date_planned_start) <= data.get('to_date'):
                                    if mrp.state == 'done':

                                        mrp_history += (mrp.date_planned_start.strftime(
                                                '%d-%m-%Y') + f' - {int(mrp.product_qty)} U, ')
                                        # if mrp.state == 'done' and mrp.date_planned_start > recent_date_mpr:
                                        mrp_product_qty = mrp.product_qty
                                        mrp_date = str(mrp.date_planned_start.strftime('%Y-%m-%d %H:%M:%S'))
                                        mrp_reference = mrp.name

                        if sales_lines:
                            sale_recent_date = datetime(year=1, month=1, day=1)
                            for lines in sales_lines:
                                if str(lines.order_id.date_order) and lines.order_id.state in ['done']:
                                        if str(lines.order_id.date_order) >= data.get('from_date') and str(
                                                lines.order_id.date_order) <= data.get('to_date'):
                                            p_sub += lines.price_subtotal

                                            p_uom_qty += lines.product_uom_qty

                                        if lines.order_id.date_order > sale_recent_date:
                                            qty = lines.product_uom_qty
                                            p_unit = lines.price_unit
                                            reference_order_sale = lines.order_id.name
                                            sale_scheduled_date = str(
                                                lines.order_id.date_order.strftime('%Y-%m-%d %H:%M:%S'))
                                            sale_recent_date = lines.order_id.date_order
                        if purchase_lines:
                            recent_date = datetime(year=1, month=1, day=1)
                            purchase_history = ''
                            for p_lines in purchase_lines:
                                if str(p_lines.order_id.date_approve):
                                    for invoice_line in p_lines.invoice_lines:
                                        if invoice_line.move_id and invoice_line.move_id.state == 'posted':
                                        #if p_lines.order_id:
                                        # if p_lines.product_qty == p_lines.qty_received:
                                            date_order = p_lines.order_id.date_approve
                                            if str(p_lines.order_id.date_approve) >= data.get('from_date') and str(
                                                    p_lines.order_id.date_approve) <= data.get('to_date'):
                                                purchase_history += (p_lines.order_id.date_approve.strftime(
                                                    '%d-%m-%Y') + f' - {int(p_lines.product_qty)} U, ')
                                                product_purchase_total += p_lines.product_qty
                                                amount_purchase_total += p_lines.price_total


                                            if date_order > recent_date:
                                                order_reference = p_lines.order_id.name
                                                company_currency = self.env['res.currency'].search(
                                                    [('name', '=', p_lines.company_id.currency_id.name)])
                                                company_price_unit = p_lines.currency_id._convert(
                                                    p_lines.price_unit, company_currency, p_lines.company_id,
                                                    p_lines.order_id.date_approve)
                                                purchase_company_p_unit_price = company_price_unit
                                                purchase_p_quantity = p_lines.product_qty
                                                purchase_p_unit_price = p_lines.price_unit
                                                purchase_date_planned = str(
                                                    p_lines.order_id.date_approve.strftime('%Y-%m-%d %H:%M:%S'))
                                                recent_date = date_order
                saller_name = ""
                delay_days = 0
                for seller in product.seller_ids:
                    saller_name = seller.name.name
                    delay_days = seller.delay
                final_dict.update({
                    #info
                    'sales_line':sales_lines,
                    'default_code': product.default_code,
                    'categ_id': product.categ_id.name,
                    'name': product.name,
                    'barcode': product.barcode,
                    'isbn': product.isbn,
                    'author': product.author,
                    'length': product.product_length,
                    'height': product.product_height,
                    'width': product.product_width,
                    'state': product.state,
                    'lst_price': product.lst_price,
                    'standard_price': product.standard_price,
                    'quantity_onhand': product.qty_available,
                    'forecasted': product.virtual_available,
                    # Sale
                    'sale_total_sales_amount': p_sub,
                    'sale_unit_price': p_unit,
                    'sale_total_sales_count': p_uom_qty,
                    'sale_last_sale_date': sale_scheduled_date,
                    'sale_reference':reference_order_sale,
                    'last_sale_qty':qty,
                    #purchase
                    'purchase_date': purchase_date_planned,
                    'purchase_reference': order_reference,
                    'purchase_quantity': purchase_p_quantity,
                    'purchase_unit_price_company': purchase_company_p_unit_price,  # in currency
                    'purchase_unit_price': purchase_p_unit_price,
                    'purchase_supplier_name': saller_name,  # in product
                    'purchase_delay_days': delay_days,
                    'purchase_history':purchase_history,
                    'product_purchase_total':product_purchase_total,
                    'amount_purchase_total': amount_purchase_total,
                    # MRP
                    'mrp_reference':mrp_reference,
                    'mrp_date': mrp_date,
                    'mrp_product_quantity': mrp_product_qty,
                    'mrp_history':mrp_history,
                })
                product_list.append(final_dict)
        next_row = 1
        for info in product_list:
            y += 1
            # INF PRODUCT
            sheet.write(y, 0, str(info.get('default_code')), format_1)
            sheet.write(y, 1, str(info.get('categ_id')), format_1)
            sheet.write(y, 2, str(info.get('name')), format_1)
            if info.get('barcode') is not False:
                sheet.write(y, 3, str(info.get('barcode')), format_1)
            if info.get('isbn') is not False:
                sheet.write(y, 4, str(info.get('isbn')), format_1)
            if info.get('author') is not False:
                sheet.write(y, 5, str(info.get('author')), format_1)
            sheet.write(y, 6, "Longitud: " + str(info.get('length')) + "\n" + "Altura: " + str(info.get('height'))  + "\n" + "Ancho: " + str(info.get('width')), format_1)
            sheet.write(y, 7, str(info.get('state')), format_1)
            sheet.write(y, 8, (info.get('lst_price')), format_number)
            sheet.write(y, 9, (info.get('standard_price')), format_number)


            # PURCHASE
            if float(info.get('purchase_quantity')) > 0:
                purchase_date = datetime.strptime(str(info.get('purchase_date')), '%Y-%m-%d %H:%M:%S').date()
                if purchase_date:
                    sheet.write(y, 10, purchase_date.strftime('%d/%m/%Y'), format_date)
                sheet.write(y, 11, (info.get('purchase_reference')), format_number)
                sheet.write(y, 12, (info.get('purchase_quantity')), format_number)
                sheet.write(y, 13, (info.get('purchase_unit_price_company')), format_number)
                sheet.write(y, 14, (info.get('purchase_unit_price')), format_number)

                if float(info.get('purchase_quantity')) and float(info.get('purchase_unit_price_company')):
                    purchase_subtotal_amount = float(info.get('purchase_quantity')) * float(
                        info.get('purchase_unit_price_company'))
                    if purchase_subtotal_amount:
                        sheet.write(y, 15, float(purchase_subtotal_amount), format_number)

                sheet.write(y, 16, (info.get('purchase_supplier_name')), format_1)
                sheet.write(y, 17, (info.get('purchase_delay_days')), format_1)
                sheet.write(y, 18, (info.get('purchase_history')), format_1)

            #  MRP
            sheet.write(y, 19, (info.get('mrp_reference')), format_1)
            if float(info.get('mrp_product_quantity')) > 0:
                mrp_date = datetime.strptime(str(info.get('mrp_date')), '%Y-%m-%d %H:%M:%S').date()
                if mrp_date:
                    sheet.write(y, 20, mrp_date.strftime('%d/%m/%Y'), format_date)
                sheet.write(y, 21, (info.get('mrp_product_quantity')), format_number)
                sheet.write(y, 22, (info.get('standard_price')), format_number)

                if float(info.get('mrp_product_quantity')) and float(info.get('standard_price')):
                    mrp_amount = float(info.get('mrp_product_quantity')) * float(info.get('standard_price'))
                    if mrp_amount:
                        sheet.write(y, 23, float(mrp_amount), format_number)

                res_config = self.env['res.config.settings'].sudo().search([], order="id desc", limit=1)
                if res_config:
                    sheet.write(y, 24, res_config.use_manufacturing_lead, format_1)

                sheet.write(y, 25, (info.get('mrp_history')), format_number)

            # SALES BETWEEN RANGE

            current_date = datetime.strptime(data.get('to_date'), "%Y-%m-%d")
            start_date = datetime.strptime(data.get('from_date'), "%Y-%m-%d")
            row = 7
            column = 26
            final_sales_total = 0
            final_product_total = 0
            while start_date <= current_date:
                month_name = start_date.strftime("%B")
                year = start_date.year
                sheet.merge_range(row,column,row, column+1, f'{month_name}\n {year}\n Monto (Q)-Unidades', header_format_month_year)
                total_sales = 0
                total_product = 0
                for line in info.get('sales_line'):
                    order_date = line.order_id.date_order
                    if line.order_id.state in ['done'] and order_date.month == start_date.month and order_date.year == start_date.year:
                        if str(order_date) >= data.get('from_date') and str(order_date) <= data.get('to_date'):
                            total_sales += line.price_subtotal
                            total_product += line.product_uom_qty

                final_sales_total += total_sales
                final_product_total += total_product

                sheet.write(row+next_row, column, round(total_sales,2), format_1)
                sheet.write(row+next_row, column+1,  int(total_product), format_1)
                if start_date.month == 12:
                    start_date = start_date.replace(year=start_date.year + 1, month=1)
                else:
                    start_date = start_date.replace(month=start_date.month + 1)
                column += 2
            if next_row == 1:
                sheet.merge_range(row-1,26,row-1,column+1, 'CANTIDAD VENDIDA POR MES/AÑO ', header_format_main)
            sheet.set_column(row, column,15 )
            sheet.merge_range(row, column,row,column+1, "Total Vendido \n en el Periodo: \n" +f'{datetime.strptime(data.get("from_date"), "%Y-%m-%d").strftime("%d/%m/%Y")} - '+ current_date.strftime("%d/%m/%Y"), header_format_month_year_final)
            sheet.write(row + next_row, column, round(final_sales_total,2), format_1)
            sheet.write(row + next_row, column+1, int(final_product_total), format_1)

            # LAST SALE
            if next_row == 1:
                sheet.merge_range(row - 1, column+2, row - 1, column+5, 'DATOS ULTIMA VENTA', header_format_main)
            sheet.write(row, column + 2,
                        "No. Orden de Venta", header_format_last_sale)
            sheet.write(row + next_row, column+2, (info.get('sale_reference')), format_1)

            sheet.write(row, column+3,
                        "Precio", header_format_last_sale)
            sheet.write(row + next_row, column+3,(info.get('sale_unit_price')) , format_1)

            sheet.write(row, column + 4,
                        "Unidades Vendidas", header_format_last_sale)
            sheet.write(row + next_row, column + 4, (info.get('last_sale_qty')), format_1)

            sheet.write(row, column + 5,
                        "Fecha Ultima Venta", header_format_last_sale)
            if info.get('sale_last_sale_date') != ' ':
                input_date_string = info.get('sale_last_sale_date')
                parsed_date = datetime.strptime(input_date_string, "%Y-%m-%d %H:%M:%S")
                formatted_date_string = parsed_date.strftime("%d/%m/%Y")
                sheet.write(row + next_row, column + 5, formatted_date_string, format_1)

            # MARGIN
            if next_row == 1:
                sheet.merge_range(row - 1, column + 6, row - 1, column + 8, 'INF. MARGEN EN EL PERIODO', header_format_main)
            total_sale_cost = 0.0
            sheet.write(row, column + 6,
                        "Costo de Ventas", header_format_margin)
            if final_product_total and float(info.get('standard_price')):
                total_sale_cost = float(info.get('standard_price')) * final_product_total
                sheet.write(row + next_row, column + 6, float(total_sale_cost), format_1)

            gross_margin = 0.0
            sheet.write(row, column + 7,
                        "Margen Bruto", header_format_margin)
            if total_sale_cost and float(info.get('sale_total_sales_amount')):
                gross_margin = final_sales_total - float(total_sale_cost)
                sheet.write(row + next_row, column + 7, float(gross_margin), format_1)

            margin_in_percentage = 0.0
            sheet.write(row, column + 8,
                        "Margen en %", header_format_margin)
            if gross_margin and total_sale_cost:
                margin_in_percentage = float(gross_margin) / float(total_sale_cost)

                sheet.write(row + next_row, column + 8, float(margin_in_percentage), format_1)

             # INVENTORY
            if next_row == 1:
                sheet.merge_range(row - 1, column + 9, row - 1, column + 11, 'RESUMEN MOV. INVENTARIO',
                                  header_format_main)
            # sheet.write(row, column + 8,
            #             "Inv. Inicial", header_format_inventory)
            # sheet.write(row + 1, column + 8, f'{closest_quant_start.quantity} U', format_1)

            sheet.write(row, column + 9,
                        "Total Compr.\n U", header_format_inventory)
            sheet.write(row + next_row, column + 9, info.get("product_purchase_total"), format_1)

            sheet.write(row, column + 10,
                        "Total Vendido\nU", header_format_inventory)
            sheet.write(row + next_row, column + 10,  int(final_product_total), format_1)

            sheet.write(row, column + 11,
                        "Inv. Final\nU", header_format_inventory)
            sheet.write(row + next_row, column + 11, info.get("quantity_onhand"), format_1)
            # column added

            sheet.write(row, column + 12,
                        "Rango de Días/Unidades Vendidas", header_format_generic)


            if final_product_total != 0:
                product_sale_day = round(dias_de_diferencia / final_product_total, 2)
            else:
                product_sale_day = 0
            sheet.write(row + next_row, column + 12, product_sale_day, header_format_generic)
            sheet.set_column(row, column+13, 18)

            sheet.write(row, column + 13,
                        "Ultimo fecha en inventario", header_format_generic
                    )

            dias_inventario = int(round(product_sale_day * int(info.get("quantity_onhand")), 0))
            fecha_actual = datetime.now()
            fecha_resultante = fecha_actual + timedelta(days=dias_inventario)
            fecha_resultante_formateada = fecha_resultante.strftime("%d %B %Y")
            sheet.write(row + next_row, column + 13, fecha_resultante_formateada, header_format_generic)

            sheet.write(row, column + 14,
                        "Recomendación de compra", header_format_generic)
            if product_sale_day != 0:
                calculo = int((dias_abastecer/product_sale_day)-info.get("quantity_onhand"))
            else:
                calculo = 0

            sheet.write(row + next_row, column + 14,calculo,
                        header_format_generic)
            next_row += 1
