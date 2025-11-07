from odoo import models, fields, api

class DocumentSignatureRequest(models.Model):
    _name = 'document.signature.request'
    _description = 'Solicitação de Assinatura de Documento'

    name = fields.Char(string='Título', required=True)
    document_id = fields.Many2one('documents.document', string='Documento')
    signer_ids = fields.One2many('document.signature.signer', 'request_id', string='Signatários')
    state = fields.Selection([
        ('draft', 'Rascunho'),
        ('sent', 'Enviado'),
        ('signed', 'Assinado'),
        ('rejected', 'Recusado')
    ], string='Status', default='draft')
    date_sent = fields.Datetime(string='Data de Envio')
    date_signed = fields.Datetime(string='Data de Assinatura')

    def action_send_request(self):
        self.state = 'sent'
        self.date_sent = fields.Datetime.now()

    def action_sign(self):
        self.state = 'signed'
        self.date_signed = fields.Datetime.now()


class DocumentSignatureSigner(models.Model):
    _name = 'document.signature.signer'
    _description = 'Signatário da Solicitação'

    name = fields.Char(string='Nome', required=True)
    email = fields.Char(string='E-mail')
    request_id = fields.Many2one('document.signature.request', string='Solicitação')
    status = fields.Selection([
        ('pending', 'Pendente'),
        ('signed', 'Assinado'),
        ('rejected', 'Recusado')
    ], string='Status', default='pending')