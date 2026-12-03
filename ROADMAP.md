# Gestão integrada de serviços, produção e rotina
## Conceito
Uma plataforma para transformar pedidos e compromissos em entregas acompanháveis. A pessoa escolhe os módulos usados no trabalho, nos estudos ou na vida pessoal. Cada espaço mantém seus participantes, documentos e permissões. A referência à TOTVS orienta a ambição de reunir gestão e produção. O primeiro produto proposto atende pequenas equipes de serviços e oficinas que hoje dividem um pedido entre mensagens, planilha, agenda e relatório.

## Um pedido de ponta a ponta
Uma cliente pede uma instalação. A atendente registra o endereço e o combinado, prepara o orçamento e marca o retorno. Quando a cliente aceita, a atendente agenda a visita. O técnico já recebe o endereço, os itens aprovados e o que precisa conferir. Se faltar uma peça, registra qual. Compras reúne as faltas de várias visitas e a atendente consegue explicar o atraso sem interromper o técnico. Na conclusão, o técnico registra material usado e evidência da entrega. O financeiro confere o valor a receber. O gestor encontra o serviço no relatório da semana.

Numa marcenaria, o pedido contém medidas, quantidade e data prometida. A aprovação cria uma ordem de produção. O responsável reserva ferragens e chapas, distribui corte, montagem e acabamento, registra perdas e combina a entrega. Se o cliente retirar duas de três peças, a terceira continua visível na fila.

## Oito módulos e a ligação entre eles
| Módulo | Função prática | Resultado reutilizado |
|---|---|---|
| Atendimento e vendas | Solicitação, orçamento, aceite e próximo contato | Cliente, itens, preço e prazo seguem para execução |
| Serviços e equipe | Visita, responsável, checklist, impedimento e conclusão pelo celular | Histórico, materiais usados e pendência financeira |
| Produção | Ordem por encomenda, etapas, quantidades, retrabalho e entrega parcial | Saldo a produzir e a entregar |
| Materiais e compras | Inventário, reserva, lista de faltas, compra e entrada | Ordens que já podem retomar o trabalho |
| Financeiro operacional | Contas a pagar e receber, baixas parciais e comprovantes | Saldo por venda, serviço ou compra |
| Administração | Integração de funcionários, manutenção e renovação de documentos | Prazos, responsáveis e evidências |
| Estudos | Sessões até a prova, caderno de erros e entregas acadêmicas | Próxima sessão ou revisão baseada na dificuldade registrada |
| Vida pessoal e civil | Matrículas, garantias, reparos, solicitações e protocolos | Lista do que falta, comprovante e data de retorno |

## Método de trabalho e interface
A tela inicial mostra o que fazer hoje, quem aguarda resposta e o que está impedido. Cada linha tem responsável, prazo e próxima ação. A atendente vê retornos prometidos, o técnico vê visitas e o coordenador vê exceções. Busca por nome ou número abre o histórico. O fechamento semanal sai dos registros de execução, poupando uma segunda rodada de digitação.

No espaço pessoal, uma matrícula reúne documentos, prazo e número de protocolo. A família pode compartilhar esse processo específico. No espaço de estudos, uma prova começa com data e assuntos. O aluno distribui sessões, registra onde errou e vê o que revisar. Um usuário pode consultar os próprios compromissos em uma agenda comum. O gestor da empresa acessa somente registros de trabalho autorizados.

## Consolidação do arquivo de 500 ideias
| Exemplos do original | Decisão |
|---|---|
| Contato, orçamento, follow-up, funil e reativação (16–30) | Uma ficha comercial com histórico e próxima ação |
| Chamados, manutenção de máquinas e calibração (35, 150, 355) | Uma ordem de serviço com modelos de checklist |
| Inventário, validade e peças de oficina (58–61, 365) | Um cadastro de material com histórico de movimentos |
| Treinamentos, licenças e apólices (55, 130, 315) | Uma rotina de vencimentos, renovação e anexos |
| Bolsas, seleções, provas e escolas técnicas (280, 390, 465, 485) | Uma ficha de oportunidade salva pelo usuário com link, requisitos e prazo |
| Certificação, orientação de TCC e revisão final (475, 490, 496) | Um planejador com data-alvo, sessões e entregas |
| Cubagem 3D, auditoria de SPED, redação jurídica especializada, previsão de maturação agrícola e auditoria curricular automática (160, 165, 405, 450, 500) | Descartadas do plano por dependerem de dados, integrações ou validação especializada com pouco reaproveitamento entre públicos |

## Roadmap
Estimativa para uma equipe pequena com acesso a usuários-piloto. O avanço depende de uma entrega testada.
| Fase | Entrega | Critério para avançar |
|---|---|---|
| Semanas 1–2 | Acompanhar dez pedidos em duas equipes. Medir tempo de cadastro, redigitações e preparação do relatório. Prototipar fila do dia, ficha, execução móvel e fechamento semanal | Atendimento e campo conseguem passar um serviço de uma pessoa para outra sem pedir novamente o contexto |
| Semanas 3–6 | Espaço empresarial, permissões, cliente, orçamento, aceite registrado, ordem, agenda, impedimento e fechamento exportável | Uma equipe conclui dez serviços reais e recupera seus históricos |
| Semanas 7–10 | Materiais usados, pendência financeira, baixa parcial e comprovante | Cinco ordens encerradas conferem com materiais usados, recebimentos e saldo em aberto |
| Semanas 11–14 | Piloto de produção em oficina ou marcenaria. Reserva, faltas, compra, etapas e entrega parcial | Duas ordens disputando a mesma peça mantêm saldo correto. Entrega parcial conserva o restante em aberto |
| Semanas 15–18 | Espaços pessoal e de estudos, protocolo, checklist documental, sessões e revisões | Uma família e um estudante acompanham compromissos reais por duas semanas e encontram a próxima ação sem ajuda |
| Após os pilotos | Modelos administrativos e primeira integração externa | Escolher a integração que eliminar mais tempo de redigitação observado por semana |

## Implementação e operação
Começar com aplicação web responsiva, um serviço de aplicação, banco relacional e armazenamento de anexos. Os primeiros registros são espaço, membro, contato, pedido, orçamento, ordem, tarefa e histórico. Acrescentar movimentação de material e lançamento financeiro nas respectivas fases. O identificador do pedido liga a entrega à venda original.

Aprovar duas vezes deve abrir a mesma ordem. Alterar o orçamento deve preservar a versão aceita. Cancelar deve registrar o motivo. Reserva e consumo de estoque têm momentos distintos. Concluir uma visita cria uma pendência para conferência financeira. O saldo recebido muda após baixa confirmada. Testar também tentativa repetida após perda de conexão no celular e isolamento entre espaços.

## Viabilidade e sucesso
Comparar ordens semelhantes antes e depois. Meta inicial proposta: reduzir em 30% os minutos administrativos por serviço e eliminar a repetição de cliente e endereço. Acompanhar reaberturas, atrasos e tempo para montar o relatório. Na produção, medir entregas no prazo e dias parados por falta de material. Nos estudos, acompanhar entregas no prazo. Na vida civil, contar retornos esquecidos e medir o tempo para encontrar um comprovante.

Hipótese comercial: espaço individual gratuito e assinatura por equipe com serviços e financeiro operacional. Produção pode ser contratada por quem trabalha sob encomenda. Testar disposição a pagar ao final do piloto, com o ganho medido pela própria equipe. A prioridade da primeira semana é observar uma preventiva, uma instalação e um reagendamento do pedido ao relatório e confrontar o protótipo com esses casos.
