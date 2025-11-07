{
    'name': 'Assinatura de Documento',
    'version': '1.0',
    'author': 'Seu Nome ou Empresa',
    'website': 'https://suaempresa.com',
    'category': 'Document Management',
    'depends': ['base', 'documents'],
    'data': [
        'security/ir.model.access.csv',
        'views/signature_request_views.xml',
    ],
    'application': True,
}