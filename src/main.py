#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import sys
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
import pytz

# Adiciona o diretório pai ao path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import SCHEDULE_HOUR, SCHEDULE_MINUTE, TIMEZONE
from src.logger import log_success, log_error, log_info, log_warning
from src.maily_client import MailyClient
from src.stravon_client import StravonClient
from src.data_extractor import DataExtractor
from src.validators import DataValidator

class MailyStravonAutomation:
    def __init__(self):
        self.maily = MailyClient()
        self.stravon = StravonClient()
        self.extractor = DataExtractor()
        self.validator = DataValidator()
        self.scheduler = BackgroundScheduler()
        self.processed_tickets = set()

    def run(self):
        """Inicia o scheduler e aguarda tarefas"""
        log_info("=" * 60)
        log_info("🚀 Iniciando Automação Maily → Stravon")
        log_info("=" * 60)

        # Testa conexões
        if not self._test_connections():
            log_error("Não conseguiu conectar com as APIs. Verifique as credenciais.")
            return False

        # Agenda a tarefa para 08:00 todo dia
        self._schedule_automation()

        # Inicia scheduler
        self.scheduler.start()

        log_success(f"Scheduler iniciado - Próxima execução: {SCHEDULE_HOUR:02d}:{SCHEDULE_MINUTE:02d}")

        try:
            while True:
                pass  # Manter o programa rodando
        except KeyboardInterrupt:
            log_info("Encerrando...")
            self.scheduler.shutdown()
            log_success("Programa finalizado")
            return True

    def _test_connections(self):
        """Testa conexão com ambas as APIs"""
        log_info("Testando conexões com as APIs...")

        maily_ok = self.maily.test_connection()
        stravon_ok = self.stravon.test_connection()

        if maily_ok and stravon_ok:
            log_success("Ambas as APIs conectadas e funcionando")
            return True
        else:
            if not maily_ok:
                log_warning("Falha ao conectar com Maily - Verifique MAILY_API_KEY e MAILY_API_URL")
            if not stravon_ok:
                log_warning("Falha ao conectar com Stravon - Verifique STRAVON_API_KEY e STRAVON_API_URL")
            return False

    def _schedule_automation(self):
        """Agenda a automação para rodar diariamente às 08:00"""
        self.scheduler.add_job(
            self._execute_automation,
            'cron',
            hour=SCHEDULE_HOUR,
            minute=SCHEDULE_MINUTE,
            timezone=TIMEZONE,
            id='maily_stravon_job',
            name='Buscar e processar alterações do Maily para Stravon'
        )

        log_info(f"Tarefa agendada para: {SCHEDULE_HOUR:02d}:{SCHEDULE_MINUTE:02d} ({TIMEZONE})")

    def _execute_automation(self):
        """Executa a automação: busca tickets, valida e envia para Stravon"""
        execution_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log_info("=" * 60)
        log_info(f"⏰ EXECUTANDO AUTOMAÇÃO - {execution_time}")
        log_info("=" * 60)

        # 1. Busca tickets abertos com 'alteração'
        tickets = self.maily.get_open_tickets(with_alteracao=True)

        if not tickets:
            log_warning("Nenhum ticket com alteração encontrado")
            return

        log_info(f"Processando {len(tickets)} ticket(s)...")

        success_count = 0
        error_count = 0

        # 2. Processa cada ticket
        for ticket in tickets:
            ticket_id = ticket.get("id")

            # Evita reprocessar mesmo ticket
            if ticket_id in self.processed_tickets:
                log_warning(f"Ticket {ticket_id} já foi processado")
                continue

            log_info(f"\n--- Processando Ticket: {ticket_id} ---")

            # 3. Extrai dados do email
            extracted_data = self.extractor.extract(ticket)

            if not extracted_data:
                log_error(f"Falha ao extrair dados do ticket {ticket_id}")
                error_count += 1
                continue

            # 4. Valida dados
            if not self.validator.validate(extracted_data):
                log_error(f"Dados inválidos para ticket {ticket_id}")
                error_count += 1
                continue

            # 5. Sanitiza dados
            clean_data = self.validator.sanitize(extracted_data)

            # 6. Verifica se pedido existe no Stravon
            if not self.stravon.verify_order_exists(clean_data["pedido_id"]):
                log_warning(f"Pedido {clean_data['pedido_id']} não encontrado no Stravon - pulando")
                error_count += 1
                continue

            # 7. Cria alteração no Stravon
            success, alteracao_id = self.stravon.create_alteracao(clean_data)

            if success:
                # 8. Marca ticket como processado no Maily (opcional)
                self.maily.mark_ticket_processed(ticket_id)
                self.processed_tickets.add(ticket_id)
                success_count += 1
                log_success(f"✅ Ticket {ticket_id} processado com sucesso!")
            else:
                error_count += 1
                log_error(f"❌ Falha ao processar ticket {ticket_id}")

        # 9. Resumo da execução
        log_info("\n" + "=" * 60)
        log_info(f"📊 RESUMO DA EXECUÇÃO")
        log_info(f"Total processado: {success_count + error_count}")
        log_success(f"Sucesso: {success_count}")
        log_error(f"Erros: {error_count}")
        log_info("=" * 60)

def main():
    """Entrada principal do programa"""
    # Verifica se as variáveis de ambiente estão configuradas
    from config.settings import MAILY_API_KEY, STRAVON_API_KEY

    if not MAILY_API_KEY:
        log_error("MAILY_API_KEY não está configurada em .env")
        sys.exit(1)

    if not STRAVON_API_KEY:
        log_error("STRAVON_API_KEY não está configurada em .env")
        sys.exit(1)

    # Inicia a automação
    automation = MailyStravonAutomation()
    automation.run()

if __name__ == "__main__":
    main()
