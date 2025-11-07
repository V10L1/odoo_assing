# Módulo de Assinatura de Documento (Odoo 19)

## Instalação

1. Copie a pasta `document_signature_request` para o diretório de addons:
   ```bash
   sudo cp -r document_signature_request /opt/odoo19/addons/
   sudo chown -R odoo19:odoo19 /opt/odoo19/addons/document_signature_request
   ```

2. Reinicie o Odoo:
   ```bash
   sudo systemctl restart odoo19
   ```

3. Atualize a lista de módulos na interface (Modo Desenvolvedor → Atualizar Lista de Aplicações).

4. Pesquise por **Assinatura de Documento** e instale.

## Atualização
```bash
sudo systemctl stop odoo19
sudo git pull
sudo systemctl start odoo19
```

## Melhorias Futuras
- Assinatura digital via certificado ICP-Brasil
- Webhook para integração com serviços externos
- Histórico de auditoria de assinaturas
