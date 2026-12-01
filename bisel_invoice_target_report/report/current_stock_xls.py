from odoo import models
from datetime import datetime, date


class StockReportXls(models.AbstractModel):
    _name = 'report.bisel_invoice_target_report.stock_report_xls'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, lines):
        journal_ids = data.get('form')['journal_ids']
        date_option = data.get('form')['date_option']
        daily_inv = data.get('form')['daily_invoice_id']
        yearly_inv = data.get('form')['yerly_invoice_id']
        weekly_inv = data.get('form')['weekly_invoice_id']
        monthly_inv = data.get('form')['monthly_invoice_id']
        daily_date = False
        year_date = False
        year_name = False
        weekly_start_date = False
        weekly_end_date = False
        yearly_start_date = False
        yearly_end_date = False
        monthly_start_date = False
        monthly_end_date = False

        if daily_inv:
            daily_target = self.env['daily.invoice.target'].browse(daily_inv)
            daily_date = daily_target.date
        if yearly_inv:
            yearly_target = self.env['yearly.invoice.target'].browse(yearly_inv)
            year_date = yearly_target.fiscal_year_id.id
            year_name = yearly_target.name
            yearly_start_date = yearly_target.start_date
            yearly_end_date = yearly_target.end_date
        if weekly_inv:
            weekly_target = self.env['weekly.invoice.target'].browse(weekly_inv)
            weekly_start_date = weekly_target.start_date
            weekly_end_date = weekly_target.end_date
        if monthly_inv:
            monthly_target = self.env['monthly.invoice.target'].browse(monthly_inv)
            monthly_start_date = monthly_target.start_date
            monthly_end_date = monthly_target.end_date

        sales_persons_ids = data.get('form')['sales_persons_ids']
        all_name = sales_persons_ids
        get_person_name = ' '
        for user in self.env['res.users'].browse(sales_persons_ids):
            get_person_name += user.name + ', '
        get_journal_name = ' '
        for journal in self.env['account.journal'].browse(journal_ids):
            get_journal_name += journal.name + ', '
        sheet = workbook.add_worksheet('Reporte de Facturacion y Metas')
        sheet.set_column(0, 0, 20)
        sheet.set_column(0, 0, 20)
        sheet.set_column(1, 1, 15)
        sheet.set_column(3, 3, 10)
        sheet.set_column(2, 2, 20)
        sheet.set_column(4, 4, 20)
        sheet.set_column(5, 5, 15)
        sheet.set_column(6, 6, 20)
        sheet.set_column(7, 7, 20)
        sheet.set_column(8, 8, 20)

        format1 = workbook.add_format(
            {'font_size': 10, 'align': 'right', 'right': True, 'left': True, 'bottom': True, 'top': True,
             'bold': True, 'fg_color': '#D7E4BC'})
        format4 = workbook.add_format(
            {'font_size': 10, 'align': 'right', 'right': True, 'left': True, 'bottom': True, 'top': True,
             'bold': True, 'fg_color': '#CCCCCC'})
        format2 = workbook.add_format(
            {'font_size': 10, 'align': 'right', 'right': True, 'left': True, 'bottom': True, 'top': True,
             'bold': True})
        format3 = workbook.add_format(
            {'font_size': 10, 'align': 'right', 'right': True, 'left': True, 'bottom': True, 'top': True,
             'num_format': '#,##0.00'
             })

        date_format3 = workbook.add_format(
            {'font_size': 10, 'align': 'right', 'right': True, 'left': True, 'bottom': True, 'top': True,
             'num_format': 'dd-mm-yyyy'
             })
        format5 = workbook.add_format(
            {'font_size': 14, 'align': 'center', 'right': True, 'left': True, 'bottom': True, 'top': True,
             'bold': True})

        sheet.merge_range('A1:I1', 'Reporte de facturacion y metas', format5)
        sheet.write(2, 0, 'Tipo de reporte:', format3)
        sheet.write(2, 1, str(date_option), format3)
        sheet.write(3, 0, 'Filtro de fecha: ', format3)
        if str(date_option) == 'monthly':
            if monthly_start_date and monthly_end_date:
                monthly_start_date = monthly_start_date.strftime('%Y-%m-%d')
                monthly_end_date = monthly_end_date.strftime('%Y-%m-%d')
                sheet.write(3, 1, str(monthly_start_date) + ' - ' + str(monthly_end_date), date_format3)
        elif str(date_option) == 'daily':
            if daily_date:
                print("daily_date-----------------", daily_date)
                daily_date = daily_date
                sheet.write(3, 1, daily_date.strftime('%d-%m-%Y'), date_format3)
        elif str(date_option) == 'yearly':
            sheet.write(3, 1, str(year_name), format3)
        elif str(date_option) == 'weekly':
            if weekly_start_date and weekly_end_date:
                weekly_start_date = weekly_start_date.strftime('%Y-%m-%d')
                weekly_end_date = weekly_end_date.strftime('%Y-%m-%d')
                sheet.write(3, 1, str(weekly_start_date) + ' - ' + str(weekly_end_date), date_format3)
        sheet.write(4, 0, 'Diarios: ' + '', format3)
        sheet.write(4, 1, get_journal_name, format3)
        sheet.write(5, 0, 'Vendedores: ' + '', format3)
        sheet.write(5, 1, get_person_name + '', format3)

        sheet.write(7, 0, 'Tienda / Vendedor', format1)
        sheet.write(7, 1, 'Meta de Facturacion (iva incl)', format1)
        sheet.write(7, 2, 'Facturacion real (iva incl)', format1)
        sheet.write(7, 3, 'Diferencia', format1)
        sheet.write(7, 4, 'Cant de facturas', format1)
        sheet.write(7, 5, 'Cant de productos ', format1)
        sheet.write(7, 6, 'Fact promedio', format1)
        sheet.write(7, 7, 'Cant promedio de producto', format1)
        sheet.write(7, 8, 'Precio producto promedio', format1)

        row = 8

        invoice_obj = self.env['account.move'].sudo()
        counter = 0
        for journal in journal_ids:
            user_obj = self.env['res.users'].sudo()
            if str(date_option) == 'monthly':
                target_id = self.env['monthly.invoice.target'].browse(data.get('form')['monthly_invoice_id'])
            if str(date_option) == 'weekly':
                target_id = self.env['weekly.invoice.target'].browse(data.get('form')['weekly_invoice_id'])
            if str(date_option) == 'daily':
                target_id = self.env['daily.invoice.target'].browse(data.get('form')['daily_invoice_id'])
            if str(date_option) == 'yearly':
                target_id = self.env['yearly.invoice.target'].browse(data.get('form')['yerly_invoice_id'])

            total_target_value = 0.0
            final_total_amount = 0
            final_inv_qty = 0
            final_difference = 0
            final_prod_qty = 0
            final_inv_average = 0
            final_prod_qty_avg = 0
            final_prod_price_avg = 0
            row += 1
            counter = row - 1
            if not sales_persons_ids:
                domain = [('state', 'not in', ['cancel', 'draft']), ('journal_id', '=', journal)]
                if str(date_option) == 'daily':
                    domain.append(('invoice_date', '=', daily_date))
                elif str(date_option) == 'yearly':
                    domain.append(('invoice_date', '<=', yearly_end_date))
                    domain.append(('invoice_date', '>=', yearly_start_date))
                elif str(date_option) == 'weekly':
                    domain.append(('invoice_date', '<=', weekly_end_date))
                    domain.append(('invoice_date', '>=', weekly_start_date))
                elif str(date_option) == 'monthly':
                    domain.append(('invoice_date', '<=', monthly_end_date))
                    domain.append(('invoice_date', '>=', monthly_start_date))
                total_sales_person_used = self.env['account.move'].read_group(domain, fields=['invoice_user_id'],
                                                                              groupby=['invoice_user_id'])

                for user in user_obj.search(['|', ('active', '=', True), ('active', '=', False)]):
                    domain = [('state', 'not in', ['cancel', 'draft']), ('journal_id', '=', journal),
                              ('user_id', '=', user.id)]
                    # domain = [('journal_id', '=', journal), ('user_id', '=', user.id)]
                    if str(date_option) == 'daily':
                        domain.append(('invoice_date', '=', daily_date))
                    if str(date_option) == 'yearly':
                        domain.append(('invoice_date', '<=', yearly_end_date))
                        domain.append(('invoice_date', '>=', yearly_start_date))
                        # domain.append(('id', '=', year_date))
                    elif str(date_option) == 'weekly':
                        domain.append(('invoice_date', '<=', weekly_end_date))
                        domain.append(('invoice_date', '>=', weekly_start_date))
                    elif str(date_option) == 'monthly':
                        domain.append(('invoice_date', '<=', monthly_end_date))
                        domain.append(('invoice_date', '>=', monthly_start_date))

                    inv_ids = invoice_obj.search(domain)
                    values = []
                    if inv_ids:
                        total_inv_qty = 0
                        total_product_qty = 0
                        total_amount = 0
                        for inv in inv_ids:
                            total_amount += inv.amount_total
                            total_inv_qty += 1
                            for line in inv.invoice_line_ids:
                                total_product_qty += line.quantity
                                final_prod_qty += line.quantity
                            line_Avg = total_amount / total_inv_qty
                            target_value = 0.0
                            if str(date_option) == 'monthly' and target_id:
                                target_value = target_id.invoice_target_amount / len(total_sales_person_used)
                                total_target_value = target_id.invoice_target_amount
                            if str(date_option) == 'weekly' and target_id:
                                target_value = target_id.invoice_target_amount / len(total_sales_person_used)
                                total_target_value = target_id.invoice_target_amount
                            if str(date_option) == 'daily' and target_id:
                                target_value = target_id.invoice_target_amount / len(total_sales_person_used)
                                total_target_value = target_id.invoice_target_amount
                            if str(date_option) == 'yearly' and target_id:
                                target_value = target_id.invoice_target_amount / len(total_sales_person_used)
                                total_target_value = target_id.invoice_target_amount
                            sheet.write(row, 0, user.name, format3)
                            sheet.write(row, 1, "{:0,.2f}".format(target_value), format3)
                            sheet.write(row, 2, "{:0,.2f}".format(total_amount), format3)
                            sheet.write(row, 3, "{:0,.2f}".format(target_value - total_amount), format3)
                            sheet.write(row, 4, "{:0,.2f}".format(total_inv_qty), format3)
                            sheet.write(row, 5, "{:0,.2f}".format(total_product_qty), format3)
                            sheet.write(row, 6, "{:0,.2f}".format(line_Avg), format3)
                            sheet.write(row, 7, "{:0,.2f}".format(total_product_qty / total_inv_qty), format3)
                            sheet.write(row, 8, "{:0,.2f}".format(total_amount / total_product_qty), format3)
                            final_total_amount += inv.amount_total
                            final_inv_qty += 1
                        row += 1
                        final_inv_average = final_inv_average + (total_amount / total_inv_qty)
                        final_prod_qty_avg = final_prod_qty_avg + (total_product_qty / total_inv_qty)
                        final_prod_price_avg = final_prod_price_avg + (total_amount / total_product_qty)
                journal_obj = self.env['account.journal'].browse(journal)
                sheet.write(counter, 0, journal_obj.name, format4)
                sheet.write(counter, 1, "{:0,.2f}".format(total_target_value), format4)
                sheet.write(counter, 2, "{:0,.2f}".format(final_total_amount), format4)
                sheet.write(counter, 3, "{:0,.2f}".format(total_target_value - final_total_amount), format4)
                sheet.write(counter, 4, "{:0,.2f}".format(final_inv_qty), format4)
                sheet.write(counter, 5, "{:0,.2f}".format(final_prod_qty), format4)
                if final_inv_qty:
                    sheet.write(counter, 6, "{:0,.2f}".format(final_total_amount / final_inv_qty), format4)
                    sheet.write(counter, 7, "{:0,.2f}".format(final_prod_qty / final_inv_qty), format4)
                else:
                    sheet.write(counter, 6, 0.0, format4)
                    sheet.write(counter, 7, 0.0, format4)
                if final_prod_qty:
                    sheet.write(counter, 8, "{:0,.2f}".format(final_total_amount / final_prod_qty), format4)
                else:
                    sheet.write(counter, 8, 0.0, format4)
                # row += counter
            else:
                for user_id in sales_persons_ids:
                    user = user_obj.browse(int(user_id))
                    domain = [('state', 'not in', ['cancel', 'draft']), ('journal_id', '=', journal),
                              ('user_id', '=', user.id)]
                    # domain = [('journal_id', '=', journal), ('user_id', '=', user.id)]
                    if str(date_option) == 'daily':
                        domain.append(('invoice_date', '=', daily_date))
                    elif str(date_option) == 'yearly':
                        # year_period_id = self.env['account.period'].search([('fiscalyear_id', '=', year_date)])
                        # year_period_id = self.env['account.fiscal.year'].search([('id', '=', year_date)])
                        domain.append(('invoice_date', '<=', yearly_end_date))
                        domain.append(('invoice_date', '>=', yearly_start_date))
                        # domain.append(('period_id', 'in', year_period_id.ids))
                        # domain.append(('fiscal_year_id', '=', year_date))
                    elif str(date_option) == 'weekly':
                        domain.append(('invoice_date', '<=', weekly_end_date))
                        domain.append(('invoice_date', '>=', weekly_start_date))
                    elif str(date_option) == 'monthly':
                        domain.append(('invoice_date', '<=', monthly_end_date))
                        domain.append(('invoice_date', '>=', monthly_start_date))
                    inv_ids = invoice_obj.search(domain)
                    values = []
                    if inv_ids:
                        total_inv_qty = 0
                        total_product_qty = 0
                        total_amount = 0
                        for inv in inv_ids:
                            total_amount += inv.amount_total
                            total_inv_qty += 1
                            for line in inv.invoice_line_ids:
                                total_product_qty += line.quantity
                                final_prod_qty += line.quantity
                            target_value = 0.0
                            if str(date_option) == 'monthly' and target_id:
                                target_value = target_id.invoice_target_amount / len(sales_persons_ids)
                                total_target_value = target_id.invoice_target_amount
                            if str(date_option) == 'weekly' and target_id:
                                target_value = target_id.invoice_target_amount / len(sales_persons_ids)
                                total_target_value = target_id.invoice_target_amount
                            if str(date_option) == 'daily' and target_id:
                                target_value = target_id.invoice_target_amount / len(sales_persons_ids)
                                total_target_value = target_id.invoice_target_amount
                            if str(date_option) == 'yearly' and target_id:
                                target_value = target_id.invoice_target_amount / len(sales_persons_ids)
                                total_target_value = target_id.invoice_target_amount
                            sheet.write(row, 0, user.name, format3)
                            sheet.write(row, 1, "{:0,.2f}".format(target_value), format3)
                            sheet.write(row, 2, "{:0,.2f}".format(total_amount), format3)
                            sheet.write(row, 3, "{:0,.2f}".format(target_value - total_amount), format3)
                            sheet.write(row, 4, "{:0,.2f}".format(total_inv_qty), format3)
                            sheet.write(row, 5, "{:0,.2f}".format(total_product_qty), format3)
                            sheet.write(row, 6, "{:0,.2f}".format(total_amount / total_inv_qty), format3)
                            sheet.write(row, 7, "{:0,.2f}".format(total_product_qty / total_inv_qty), format3)
                            sheet.write(row, 8, "{:0,.2f}".format(total_amount / total_product_qty), format3)
                            final_total_amount += inv.amount_total
                            final_inv_qty += 1
                        row += 1
                        final_inv_average += total_amount / total_inv_qty
                        final_prod_qty_avg += total_product_qty / total_inv_qty
                        final_prod_price_avg += total_amount / total_product_qty

                journal_obj = self.env['account.journal'].browse(journal)
                sheet.write(counter, 0, journal_obj.name, format4)
                sheet.write(counter, 1, "{:0,.2f}".format(total_target_value), format4)
                sheet.write(counter, 2, "{:0,.2f}".format(final_total_amount), format4)
                sheet.write(counter, 3, "{:0,.2f}".format(total_target_value - final_total_amount), format4)
                sheet.write(counter, 4, "{:0,.2f}".format(final_inv_qty), format4)
                sheet.write(counter, 5, "{:0,.2f}".format(final_prod_qty), format4)
                if final_inv_qty:
                    sheet.write(counter, 6, "{:0,.2f}".format(final_total_amount / final_inv_qty), format4)
                    sheet.write(counter, 7, "{:0,.2f}".format(final_prod_qty / final_inv_qty), format4)
                else:
                    sheet.write(counter, 6, 0.0, format4)
                    sheet.write(counter, 7, 0.0, format4)
                if final_prod_qty:
                    sheet.write(counter, 8, "{:0,.2f}".format(final_total_amount / final_prod_qty), format4)
                else:
                    sheet.write(counter, 8, 0.0, format4)
                # row += counter
        return True

    def generate_xlsx_report1(self, workbook, data, lines):
        journal_ids = data.get('form')['journal_ids']
        date_option = data.get('form')['date_option']
        period_id = data.get('form')['period_id']
        sales_persons_ids = data.get('form')['sales_persons_ids']
        invoice_obj = self.env['account.move'].sudo()
        journal_obj = self.env['account.journal'].sudo()
        user_obj = self.env['res.users'].sudo()
        sheet = workbook.add_worksheet('Reporte de facturacion y metas')
        sheet.set_column(0, 0, 20)
        sheet.set_column(0, 0, 20)
        sheet.set_column(1, 1, 15)
        sheet.set_column(3, 3, 10)
        sheet.set_column(2, 2, 20)
        sheet.set_column(4, 4, 20)
        sheet.set_column(5, 5, 15)
        sheet.set_column(6, 6, 20)
        sheet.set_column(7, 7, 20)
        sheet.set_column(8, 8, 20)

        format1 = workbook.add_format(
            {'font_size': 10, 'align': 'center', 'right': True, 'left': True, 'bottom': True, 'top': True,
             'bold': True, 'fg_color': '#D7E4BC'})
        format4 = workbook.add_format(
            {'font_size': 10, 'align': 'right', 'right': True, 'left': True, 'bottom': True, 'top': True,
             'bold': True, 'fg_color': '#CCCCCC'})
        format2 = workbook.add_format(
            {'font_size': 10, 'align': 'right', 'right': True, 'left': True, 'bottom': True, 'top': True,
             'bold': True})
        format3 = workbook.add_format(
            {'font_size': 10, 'align': 'center', 'right': True, 'left': True, 'bottom': True, 'top': True,
             })
        journal_details = ''
        for journal in journal_obj.browse(journal_ids):
            journal_details += ', ' + journal.name
        sale_person_details = ''
        for person in user_obj.browse(sales_persons_ids):
            sale_person_details += ', ' + person.name
        sheet.write(1, 0, 'Reporte de facturacion y metas', format2)
        sheet.write(2, 0, 'Tipo de reporte:' + str(date_option), format3)
        sheet.write(3, 0, 'Filtro de fecha: ', format3)
        sheet.write(4, 0, 'Diarios: ' + journal_details, format3)
        sheet.write(5, 0, 'Vendedores: ' + sale_person_details, format3)
        sheet.write(7, 0, 'Tienda / Vendedor', format1)
        sheet.write(7, 1, 'Meta de facturacion', format1)
        sheet.write(7, 2, 'Facturacion real (iva incl)', format1)
        sheet.write(7, 3, 'Diferencia', format1)
        sheet.write(7, 4, 'Cant de facturas', format1)
        sheet.write(7, 5, 'Cant de productos', format1)
        sheet.write(7, 6, 'Fact promedio', format1)
        sheet.write(7, 7, 'Cant promedio de producto', format1)
        sheet.write(7, 8, 'Precio producto promedio', format1)

        row = 7

        sheet.write(13, 0, 'Total', format2)

        make_list = []
        for journal in journal_ids:
            domain = [('journal_id', '=', journal)]
            if period_id:
                domain.append(('period_id', '=', period_id))
            if sales_persons_ids:
                domain.append(('user_id', 'in', sales_persons_ids))
            inv_ids = invoice_obj.search(domain)
            add_inv_details = []
            inv_qty = 0.0
            total_qty = 0.0
            for inv in inv_ids:
                if sales_persons_ids:
                    # if inv.user_id.id in sales_persons_ids:
                    if add_inv_details:
                        for addinv in add_inv_details:
                            if inv.user_id.id != addinv.get('user_id'):
                                inv_qty += 1
                                for line in inv.invoice_line_ids:
                                    total_qty += line.quantity
                                add_inv_details.append({
                                    'invoice_target': 0.0,
                                    'amount_total': inv.amount_total,
                                    'user_name': inv.user_id.name,
                                    'user_id': inv.user_id.id,
                                    'product_quantity': inv_qty,
                                    'inv_quantity': total_qty,
                                })
                            else:

                                inv_qty += 1
                                #     total_qty = 0.0
                                for line in inv.invoice_line_ids:
                                    total_qty += line.quantity
                                addinv.update({
                                    'amount_total': addinv.get('amount_total') + inv.amount_total,
                                    'product_quantity': total_qty,
                                    'inv_quantity': inv_qty,
                                })
                    else:
                        for line in inv.invoice_line_ids:
                            total_qty += line.quantity
                        inv_qty += 1
                        add_inv_details.append({
                            'invoice_target': 0.0,
                            'amount_total': inv.amount_total,
                            'user_name': inv.user_id.name,
                            'user_id': inv.user_id.id,
                            'product_quantity': total_qty,
                            'inv_quantity': inv_qty,
                        })
                else:
                    if add_inv_details:
                        for addinv in add_inv_details:
                            if inv.user_id.id != addinv.get('user_id'):
                                inv_qty = 0.0
                                inv_qty += 1
                                total_qty = 0.0
                                for line in inv.invoice_line_ids:
                                    total_qty += line.quantity
                                add_inv_details.append({
                                    'invoice_target': 0.0,
                                    'amount_total': inv.amount_total,
                                    'user_name': inv.user_id.name,
                                    'user_id': inv.user_id.id,
                                    'product_quantity': inv_qty,
                                    'inv_quantity': total_qty,
                                })
                            else:
                                # if addinv.get('user_id') == inv.user_id.id:
                                inv_qty += 1
                                for line in inv.invoice_line_ids:
                                    total_qty += line.quantity
                                addinv.update({
                                    'amount_total': addinv.get('amount_total') + inv.amount_total,
                                    'product_quantity': addinv.get('product_quantity') + total_qty,
                                    'inv_quantity': inv_qty,
                                    'user_id': inv.user_id.id,
                                })
                    else:
                        total_qty = 0.0
                        for line in inv.invoice_line_ids:
                            total_qty += line.quantity
                        add_inv_details.append({
                            'invoice_target': 0.0,
                            'amount_total': inv.amount_total,
                            'user_name': inv.user_id.name,
                            'user_id': inv.user_id.id,
                            'product_quantity': total_qty,
                            'inv_quantity': 1,
                        })
            total_target = self.env['invoice.target'].search([('journal_id', '=', journal)])
            amount_daywise = 0
            for total in total_target:
                amount_daywise += total.monthly_invoice_target
            journal_name = journal_obj.browse(journal)
            make_list.append(
                {'journal_id': journal_name.name, 'invoice_target': amount_daywise, 'add_inv_details': add_inv_details})

        for target in make_list:
            sheet.write(row + 1, 0, target.get('journal_id'), format4)
            sheet.write(row + 1, 1, target.get('invoice_target'), format4)
            inv_total = 0
            differece = 0
            inv_qty = 0
            product_qty = 0
            inv_avg = 0
            prod_qty = 0
            prod_price = 0
            total_raw = 2
            row += 2
            for journal in target.get('add_inv_details'):
                total_raw += 1
                sheet.write(row, 0, journal.get('user_name'), format3)
                sheet.write(row, 1, journal.get('invoice_target'), format3)
                sheet.write(row, 2, journal.get('amount_total'), format3)
                sheet.write(row, 3, journal.get('invoice_target') - journal.get('amount_total'), format3)
                sheet.write(row, 4, journal.get('inv_quantity'), format3)
                sheet.write(row, 5, journal.get('product_quantity'), format3)
                sheet.write(row, 6, journal.get('amount_total') / journal.get('inv_quantity'), format3)
                sheet.write(row, 7, journal.get('product_quantity') / journal.get('inv_quantity'), format3)
                sheet.write(row, 8, journal.get('amount_total') / journal.get('product_quantity'), format3)
                inv_total += journal.get('amount_total')
                differece += journal.get('invo  ice_target') - journal.get('amount_total')
                inv_qty += journal.get('inv_quantity')
                product_qty += journal.get('product_quantity')
                inv_avg += journal.get('amount_total') / journal.get('inv_quantity')
                prod_qty += journal.get('product_quantity') / journal.get('inv_quantity')
                prod_price += journal.get('amount_total') / journal.get('product_quantity')
                row += 1
            sheet.write(row + 1 - total_raw, 2, inv_total, format4)
            sheet.write(row + 1 - total_raw, 3, differece, format4)
            sheet.write(row + 1 - total_raw, 4, inv_qty, format4)
            sheet.write(row + 1 - total_raw, 5, product_qty, format4)
            sheet.write(row + 1 - total_raw, 6, inv_avg, format4)
            sheet.write(row + 1 - total_raw, 7, prod_qty, format4)
            sheet.write(row + 1 - total_raw, 8, prod_price, format4)

# StockReportXls('report.export_stockinfo_xls.stock_report_xls', 'account.move')
