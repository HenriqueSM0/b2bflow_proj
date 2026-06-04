# Módulo responsável por buscar contatos no Supabase.

import logging
import os

from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

logger = logging.getLogger(__name__)

SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_KEY')
TABLE_NAME = os.getenv('SUPABASE_TABLE')

def get_supabase_client() :
    if not SUPABASE_URL or not SUPABASE_KEY :
        logger.error('Variáveis SUPABASE_URL e SUPABASE_KEY não configuradas no .env')
        return None
    return create_client(SUPABASE_URL, SUPABASE_KEY)

def get_contacts() :

    # Retorna lista de contatos da tabela no Supabase.
    # Cada contato deve ter os campos: name (str) e phone (str).
    
    try:
        client = get_supabase_client()
        if client is None:
            logger.error('Cliente Supabase não inicializado.')
            return []
        response = client.table(TABLE_NAME).select('name, phone').execute()
        contacts = response.data or []
        logger.info(f'Contatos recuperados do Supabase: {len(contacts)}')
        return contacts
    except Exception as e:
        logger.error(f'Erro ao buscar contatos no Supabase: {e}')
        return []