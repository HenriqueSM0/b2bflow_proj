# Módulo responsável pelo envio de mensagens via Z-API.

import logging
import os

import requests
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

ZAPI_INSTANCE_ID = os.getenv('ZAPI_INSTANCE_ID')
ZAPI_TOKEN = os.getenv('ZAPI_TOKEN')
ZAPI_CLIENT_TOKEN = os.getenv('ZAPI_CLIENT_TOKEN')


ZAPI_BASE_URL = (f'https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}')

def send_message(phone: str, message: str):

    
    # Envia uma mensagem de texto via Z-API.

    # Recebe :
    #    phone: Número no formato 5511999999999 (DDI + DDD + número, sem + ou espaços).
    #    message: Texto a ser enviado.

    # Retorna :
    #    True se enviado com sucesso, False caso contrário.

    if not ZAPI_INSTANCE_ID or not ZAPI_TOKEN or not ZAPI_CLIENT_TOKEN:
        logger.error('Variáveis ZAPI_INSTANCE_ID, ZAPI_TOKEN e ZAPI_CLIENT_TOKEN não configuradas.')
        return False
    url = f'{ZAPI_BASE_URL}/send-text'

    headers = {
        'Content-Type': 'application/json',
        'Client-Token': ZAPI_CLIENT_TOKEN,
    }
    data = {
        'phone': phone,
        'message': message,
    }
    try:
        response = requests.post(url, json=data, headers=headers, timeout=10)
        response.raise_for_status()
        logger.debug(f'Z-API response ({phone}): {response.json()}')
        return True
    except requests.exceptions.HTTPError as e:
        logger.error(f'Erro HTTP ao enviar para {phone}: {e} — {e.response.text}')
    except requests.exceptions.ConnectionError:
        logger.error(f'Erro de conexão ao enviar para {phone}. Verifique sua rede.')
    except requests.exceptions.Timeout:
        logger.error(f'Timeout ao enviar para {phone}.')
    except Exception as e:
        logger.error(f'Erro inesperado ao enviar para {phone}: {e}')

    return False



