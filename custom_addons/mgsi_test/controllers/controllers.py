# from odoo import http


# class MgsiTest(http.Controller):
#     @http.route('/mgsi_test/mgsi_test', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/mgsi_test/mgsi_test/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('mgsi_test.listing', {
#             'root': '/mgsi_test/mgsi_test',
#             'objects': http.request.env['mgsi_test.mgsi_test'].search([]),
#         })

#     @http.route('/mgsi_test/mgsi_test/objects/<model("mgsi_test.mgsi_test"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('mgsi_test.object', {
#             'object': obj
#         })

