import csv
import smtplib
from email.message import EmailMessage
import os 
from dotenv import load_dotenv

ARQUIVO_CSV = 'projetos.csv' #suba um csv com esse nome
COLUNA_EMAIL = 'E-mail:'
COLUNA_NOME = 'Autor de contato:'
COLUNA_PROJETO = 'Título do projeto:'
COLUNA_DIA = 'Data:'
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587

def enviar_emails(email_remetente, senha_remetente):
    """
    Lê o arquivo CSV e envia um e-mail para cada participante.
    """
    try:
        with open(ARQUIVO_CSV, mode='r', encoding='utf-8') as file:
            leitor_csv = csv.DictReader(file)
            
            print(f"Conectando ao servidor {SMTP_SERVER}...")
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls() 
                server.login(email_remetente, senha_remetente)
                print("Login realizado com sucesso.")

                contador = 0
                for linha in leitor_csv:
                    try:
                        destinatario_email = linha[COLUNA_EMAIL].strip()
                        destinatario_nome = linha[COLUNA_NOME].strip()
                        projeto_titulo = linha[COLUNA_PROJETO].strip()
                        dia_apresentacao = linha[COLUNA_DIA].strip()

                        if not destinatario_email:
                            print(f"AVISO: Linha para o projeto '{projeto_titulo}' sem e-mail. Pulando.")
                            continue

                        msg = EmailMessage()
                        
                        corpo_email = f"""Olá, {destinatario_nome}!

Tudo bem?

Este é um e-mail de confirmação sobre a sua participação na Mostra de Projetos.

Dados do projeto:

Título: {projeto_titulo}

Dia da Apresentação: {dia_apresentacao}
Todas as apresentações serão feitas no prédio do novo restaurante do campus. Solicitamos que visitem o local para verificar as instalações e montagem dos protótipos ou exposição dos banners.
As apresentações do dia 25/11 serão das 14h às 18h
As apresentações dos dias 26 e 27/11 serão das 9h às 17h.
Caso haja apresentação de protótipos, não será necessário o uso de banner.
No entanto, caso o banner ainda seja desejado, utilize o modelo elaborado para a Mostra: https://docs.google.com/presentation/d/1iNWFP3yJQ9uO4_LL4Wlinpd5dVJM0wYz/edit?usp=sharing&ouid=105335526010367035354&rtpof=true&sd=true

Atenciosamente,
Organização da Mostra de Projetos
"""
                        
                        msg.set_content(corpo_email, charset='utf-8')

                        msg['Subject'] = "Confirmação de Apresentação – Mostra de Projetos"
                        msg['From'] = email_remetente
                        msg['To'] = destinatario_email

                        server.send_message(msg)
                        
                        print(f"E-mail enviado com sucesso para: {destinatario_email}")
                        contador += 1

                    except smtplib.SMTPException as e:
                        print(f"ERRO ao enviar para {destinatario_email}: {e}")
                    except KeyError as e:
                        print(f"ERRO: Coluna {e} não encontrada no CSV. Verifique os nomes das colunas.")
                        print(f"Colunas esperadas: {COLUNA_EMAIL}, {COLUNA_NOME}, {COLUNA_PROJETO}, {COLUNA_DIA}")
                        break 
                
                print(f"\nOperação concluída. Total de e-mails enviados: {contador}")

    except FileNotFoundError:
        print(f"ERRO: Arquivo '{ARQUIVO_CSV}' não encontrado.")
        print("Por favor, verifique se o arquivo está na mesma pasta do script.")
    except smtplib.SMTPAuthenticationError:
        print("ERRO: Falha na autenticação. Verifique seu e-mail e senha (ou Senha de App).")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    print("--- Script de Envio de E-mails da Mostra de Projetos ---")
    
    load_dotenv()
    
    meu_email = os.getenv("EMAIL_REMETENTE")
    minha_senha = os.getenv("SENHA_APP")
    
    if not meu_email or not minha_senha:
        print("ERRO: Variáveis de ambiente 'EMAIL_REMETENTE' ou 'SENHA_APP' não encontradas.")
        print("Por favor, crie um arquivo .env com essas variáveis.")
    else:
        enviar_emails(meu_email, minha_senha)