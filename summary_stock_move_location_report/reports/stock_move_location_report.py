from odoo import models
from itertools import groupby


class Summarystock_moveLocationReportXls(models.AbstractModel):
    _name = 'report.summary_stock_move_location_report.ssml_report_xls'
    _inherit = 'report.report_xlsx.abstract'
    _description = "Summary Stock Move Location Report"

    def generate_xlsx_report(self, workbook, data, lines):
        source_location_id = self.env['stock.location'].search([('id', '=', data.get('source_location_id'))])
        destination_location_id = self.env['stock.location'].search([('id', '=', data.get('destination_location_id'))])

        header = workbook.add_format(
            {'font_size': 11, 'align': 'center', 'valign': 'vcenter', 'border': 1, 'bold': True})
        header_2 = workbook.add_format(
            {'font_size': 14, 'align': 'left', 'valign': 'vcenter', 'border': 1, 'bold': True})
        format = workbook.add_format({'font_size': 11, 'align': 'left', 'border': 1, 'bold': True})
        format_1 = workbook.add_format({'font_size': 11, 'align': 'left', 'valign': 'vcenter', 'border': 0})
        format_2 = workbook.add_format({'font_size': 11, 'align': 'left', 'valign': 'vcenter', 'border': 1, })
        format_number = workbook.add_format({'font_size': 11, 'align': 'right', 'valign': 'vcenter', 'border': 0, 'num_format': '#,##0.00'})

        sheet = workbook.add_worksheet("RESUMEN_MOVIMIENTOS_UBICACION")
        sheet_1 = workbook.add_worksheet("MOVIMIENTOS_COSTO_0")

        sheet.set_column('A:A', 30)
        sheet.set_column('B:B', 30)
        sheet.set_column('C:C', 30)
        sheet.set_column('D:D', 40)
        sheet_1.set_column('A:A', 30)
        sheet_1.set_column('B:B', 30)
        sheet_1.set_column('C:C', 30)
        sheet_1.set_column('D:D', 30)
        sheet_1.set_column('E:E', 30)
        sheet_1.set_column('F:F', 30)

        sheet.write(0, 0, 'COMPAÑIA', format)
        sheet.write(0, 1, self.env.company.name, format_2)
        sheet.write(1, 0, 'FECHA INICIAL', format)
        sheet.write(1, 1, data.get('start_date'), format_2)
        sheet.write(2, 0, 'FECHA FINAL', format)
        sheet.write(2, 1, data.get('end_date'), format_2)
        sheet_1.write(0, 0, 'COMPAÑIA', format)
        sheet_1.write(0, 1, self.env.company.name, format_2)
        sheet_1.write(1, 0, 'FECHA INICIAL', format)
        sheet_1.write(1, 1, data.get('start_date'), format_2)
        sheet_1.write(2, 0, 'FECHA FINAL', format)
        sheet_1.write(2, 1, data.get('end_date'), format_2)

        sheet.write(4, 0, 'UBICACIÓN ORIGEN', header)
        sheet.write(4, 1, 'UBICACIÓN DESTINO', header)
        sheet.write(4, 2, 'CANTIDAD', header)
        sheet.write(4, 3, 'COSTO TOTAL HISTORICO', header)
        y = 4

        stock_move_id = ""
        if data.get('start_date') and data.get('end_date') and not source_location_id and not destination_location_id:
            stock_move_id = self.env['stock.move'].search(
                [('state', '=', 'done'), ('date', '>=', data.get('start_date')), ('date', '<=', data.get('end_date'))],
                order="location_id,location_dest_id asc")

        elif source_location_id and data.get('start_date') and data.get('end_date') and not destination_location_id:
            stock_move_id = self.env['stock.move'].search(
                [('location_id', '=', source_location_id.id), ('state', '=', 'done'),
                 ('date', '>=', data.get('start_date')), ('date', '<=', data.get('end_date'))],
                order="location_id,location_dest_id asc")

        elif destination_location_id and data.get('start_date') and data.get('end_date') and not source_location_id:
            stock_move_id = self.env['stock.move'].search(
                [('location_dest_id', '=', destination_location_id.id), ('state', '=', 'done'),
                 ('date', '>=', data.get('start_date')), ('date', '<=', data.get('end_date'))],
                order="location_id,location_dest_id asc")

        elif source_location_id and destination_location_id and data.get('start_date') and data.get('end_date'):
            stock_move_id = self.env['stock.move'].search(
                [('location_id', '=', source_location_id.id), ('location_dest_id', '=', destination_location_id.id),
                 ('state', '=', 'done'), ('date', '>=', data.get('start_date')), ('date', '<=', data.get('end_date'))],
                order="location_id,location_dest_id asc")

        if stock_move_id:
            total_layer_cose = 0.0
            a = 4
            sm_list = []
            for stock_moves in stock_move_id:
                for layer in stock_moves.stock_valuation_layer_ids:

                    sm_vals = {
                        'location_id_name': stock_moves.location_id.complete_name,
                        'location_dest_id_name': stock_moves.location_dest_id.complete_name,
                        'quantity_done': stock_moves.quantity_done,
                        'value': layer.value,
                    }
                    sm_list.append(sm_vals)
            for grouping_keys, vals in groupby(sm_list, key=lambda x: (
                    x.get('location_id_name'), x.get('location_dest_id_name'))):
                a += 1
                qty = 0
                value = 0
                for sm in sm_list:
                    if sm.get('location_id_name') == grouping_keys[0] and sm.get('location_dest_id_name') == \
                            grouping_keys[1]:
                        qty += float(sm.get('quantity_done'))
                        value += float(sm.get('value'))

                sheet.write(a, 0, grouping_keys[0], format_1)
                sheet.write(a, 1, grouping_keys[1], format_1)
                sheet.write(a, 2, float(qty), format_number)
                sheet.write(a, 3, float(value), format_number)

            for stock_move in stock_move_id:
                for layers in stock_move.stock_valuation_layer_ids:
                    if layers.value == 0.00:
                        total_layer_cose += abs(layers.value)
                        # sheet_1
                        y += 1
                        sheet_1.write(y, 0, stock_move.product_id.display_name, header_2)
                        y += 1
                        sheet_1.write(y, 0, 'REFERENCIA', header)
                        sheet_1.write(y, 1, 'ORIGEN', header)
                        sheet_1.write(y, 2, 'UBICACIÓN ORIGEN', header)
                        sheet_1.write(y, 3, 'UBICACIÓN DESTINO', header)
                        sheet_1.write(y, 4, 'CANTIDAD', header)
                        sheet_1.write(y, 5, 'COSTO', header)
                        y += 1
                        sheet_1.write(y, 0, stock_move.reference, format_1)
                        sheet_1.write(y, 1, stock_move.origin, format_1)
                        sheet_1.write(y, 2, stock_move.location_id.complete_name, format_1)
                        sheet_1.write(y, 3, stock_move.location_dest_id.complete_name, format_1)
                        sheet_1.write(y, 4, stock_move.quantity_done, format_1)
                        sheet_1.write(y, 5, total_layer_cose, format_number)
                        y += 1
                        sheet_1.write(y, 3, 'Total', header)
                        sheet_1.write(y, 4, stock_move.quantity_done, format_1)
                        sheet_1.write(y, 5, total_layer_cose, format_1)
                        y += 1

        return
