\# 📊 Excel Data Automation



Projeto de automação desenvolvido em Python para realizar a limpeza, validação e organização de dados em planilhas Excel.



A aplicação processa uma base de clientes, identifica registros duplicados, valida e-mails e idades e gera novas planilhas com os resultados do processamento.



\## 🚀 Funcionalidades



\- Leitura de arquivos Excel.

\- Limpeza de espaços desnecessários nos nomes.

\- Identificação e remoção de registros duplicados.

\- Validação de endereços de e-mail.

\- Validação de idades.

\- Separação de registros válidos e inválidos.

\- Exportação de planilhas com os resultados.

\- Geração de relatório resumido do processamento.

\- Registro de atividades e erros em arquivo de log.

\- Testes automatizados com Pytest.



\## 🛠️ Tecnologias utilizadas



\- Python

\- Pandas

\- OpenPyXL

\- Pytest

\- Git e GitHub



\## 📁 Estrutura do projeto



```text

excel-data-automation/

│

├── data/

│   ├── entrada/

│   └── saida/

│

├── logs/

│

├── src/

│   ├── configuracao\_log.py

│   ├── limpeza.py

│   ├── main.py

│   ├── relatorio.py

│   └── validacao.py

│

├── tests/

│   ├── test\_limpeza.py

│   ├── test\_relatorio.py

│   └── test\_validacao.py

│

├── criar

