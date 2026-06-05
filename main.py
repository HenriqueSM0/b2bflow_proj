# b2bflow Challenge - Estágio Python
# Autor: Henrique Siqueira
# Descrição: Lê contatos do Supabase e envia mensagens personalizadas via Z-API.

import logging
from src.supabase_client import get_contacts
from src.zapi_client import send_message

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('logs/app.log'),
    ],
)
logger = logging.getLogger(__name__)

def main() :
    logger.info('=== Iniciando envio de mensagens b2bflow ===')
    contacts = get_contacts()
    if not contacts:
        logger.warning('Nenhum contato encontrado no Supabase.')
        return
    logger.info(f'{len(contacts)} contato(s) encontrado(s).')

    success_count = 0
    failure_count = 0

    for contact in contacts :
        name = contact.get('name')
        phone = contact.get('phone')
        if not name or not phone : 
            logger.warning(f'Contato ignorado por estar com dados incompletos: {contact}')
        else :
            message = f'Olá {name}, tudo bem com você?'
            ok = send_message(phone, message)
            if ok:
                logger.info(f'✅ Mensagem enviada para {name} ({phone})')
                success_count += 1
            else:
                logger.error(f'❌ Falha ao enviar para {name} ({phone})')
                failure_count += 1

    logger.info(f'=== Concluído: {success_count} enviado(s), {failure_count} falha(s) ===')

if __name__ == '__main__':
    main()
