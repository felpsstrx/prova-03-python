INSERT INTO filial (nome, endereco, cidade, telefone) VALUES
('AutoMax Centro', 'Av. Fernandes Lima, 1500', 'Maceió', '8232150001'),
('AutoMax Jatiúca', 'Av. Álvaro Otacílio, 3200', 'Maceió', '8232150002'),
('AutoMax Arapiraca', 'Rua Expedicionários Brasileiros, 850', 'Arapiraca', '8235220003');

INSERT INTO marca (nome, pais_origem) VALUES
('Toyota', 'Japão'),
('Honda', 'Japão'),
('Volkswagen', 'Alemanha'),
('Chevrolet', 'Estados Unidos'),
('Hyundai', 'Coreia do Sul'),
('Jeep', 'Estados Unidos');

INSERT INTO modelo (nome, categoria, motorizacao, tipo_combustivel, cod_marca) VALUES
('Corolla', 'Sedan', '2.0', 'Flex', 1),
('Hilux', 'Picape', '2.8', 'Diesel', 1),
('Civic', 'Sedan', '2.0', 'Flex', 2),
('HR-V', 'SUV', '1.5', 'Flex', 2),
('T-Cross', 'SUV', '1.0 TSI', 'Flex', 3),
('Polo', 'Hatch', '1.0 TSI', 'Flex', 3),
('Onix', 'Hatch', '1.0 Turbo', 'Flex', 4),
('Tracker', 'SUV', '1.2 Turbo', 'Flex', 4),
('Creta', 'SUV', '1.0 Turbo', 'Flex', 5),
('Compass', 'SUV', '1.3 Turbo', 'Flex', 6);

INSERT INTO veiculo
  (chassi, placa, cor, ano_fabricacao, ano_modelo, quilometragem,
   situacao, preco_venda, cod_modelo, cod_filial) VALUES
('9BDAMX00000000001', NULL, 'Branco', 2026, 2026, 0, 'novo', 155000, 1, 1),
('9BDAMX00000000002', 'QWE1A23', 'Prata', 2022, 2023, 41000, 'seminovo', 119000, 1, 1),
('9BDAMX00000000003', NULL, 'Preto', 2026, 2026, 0, 'novo', 175000, 3, 2),
('9BDAMX00000000004', 'RTY2B34', 'Vermelho', 2022, 2022, 60000, 'seminovo', 98000, 3, 1),
('9BDAMX00000000005', NULL, 'Cinza', 2026, 2026, 0, 'novo', 260000, 2, 2),
('9BDAMX00000000006', NULL, 'Branco', 2026, 2027, 0, 'novo', 189900, 4, 2),
('9BDAMX00000000007', 'SDF3C45', 'Azul', 2023, 2024, 28500, 'seminovo', 112000, 5, 1),
('9BDAMX00000000008', NULL, 'Prata', 2026, 2026, 0, 'novo', 109900, 6, 3),
('9BDAMX00000000009', 'GHJ4D56', 'Branco', 2021, 2021, 72000, 'seminovo', 68500, 7, 3),
('9BDAMX00000000010', NULL, 'Vermelho', 2026, 2027, 0, 'novo', 139900, 8, 1),
('9BDAMX00000000011', NULL, 'Cinza', 2026, 2026, 0, 'novo', 152900, 9, 2),
('9BDAMX00000000012', 'KLZ5E67', 'Preto', 2024, 2024, 19000, 'seminovo', 168000, 10, 3),
('9BDAMX00000000013', NULL, 'Branco', 2026, 2026, 0, 'novo', 104900, 7, 1),
('9BDAMX00000000014', 'MNB6F78', 'Prata', 2023, 2023, 35000, 'seminovo', 129000, 4, 1);

INSERT INTO cliente (cpf, nome, data_nascimento, telefone, email, endereco) VALUES
('11122233344', 'Ana Beatriz Lima', '1991-03-14', '82988110001', 'ana@email.com', 'Maceió'),
('22233344455', 'Carlos Eduardo Souza', '1985-07-02', '82988110002', 'carlos@email.com', 'Maceió'),
('33344455566', 'Fernanda Albuquerque', '1979-11-23', '82988110003', 'fernanda@email.com', 'Maceió'),
('44455566677', 'Ricardo Tavares', '1988-05-30', '82988110004', 'ricardo@email.com', 'Arapiraca'),
('55566677788', 'Juliana Melo', '1995-12-08', '82988110005', 'juliana@email.com', 'Maceió'),
('66677788899', 'Marcos Rocha', '1982-01-19', '82988110006', 'marcos@email.com', 'Rio Largo');

INSERT INTO vendedor
  (matricula, nome, cpf, data_admissao, salario, percentual_comissao, cod_filial) VALUES
(1001, 'Paulo Henrique', '12345678901', '2019-02-04', 3800, 2.50, 1),
(1002, 'Larissa Moura', '23456789012', '2020-06-15', 3500, 2.00, 2),
(1003, 'Bruno Cavalcante', '34567890123', '2022-03-01', 3200, 1.80, 3),
(1004, 'Camila Ferreira', '45678901234', '2023-08-21', 3000, 1.50, 1);

INSERT INTO venda
  (data_venda, valor_total, desconto, forma_pagamento, cpf_cliente, matricula_vendedor) VALUES
('2026-09-15', 96000, 2000, 'Financiamento', '11122233344', 1001),
('2026-10-03', 170000, 5000, 'PIX', '22233344455', 1002),
('2026-11-08', 162000, 3000, 'Financiamento', '44455566677', 1003),
('2026-11-19', 110000, 0, 'Cartão', '55566677788', 1001),
('2026-11-27', 166000, 4000, 'PIX', '66677788899', 1004);

INSERT INTO item_venda (chassi, num_venda, valor_negociado) VALUES
('9BDAMX00000000004', 1, 98000),
('9BDAMX00000000003', 2, 175000),
('9BDAMX00000000012', 3, 165000),
('9BDAMX00000000007', 4, 110000),
('9BDAMX00000000009', 5, 67000),
('9BDAMX00000000013', 5, 103000);

INSERT INTO financiamento
  (banco, num_parcelas, valor_parcela, taxa_juros, valor_entrada, num_venda) VALUES
('Banco do Brasil', 48, 2100, 1.49, 20000, 1),
('Itaú', 36, 3975.29, 1.39, 50000, 3);

INSERT INTO test_drive (data_test_drive, hora, duracao_min, cpf_cliente, chassi) VALUES
('2026-09-10', '10:00', 30, '11122233344', '9BDAMX00000000004'),
('2026-09-28', '14:30', 40, '22233344455', '9BDAMX00000000003'),
('2026-10-10', '09:00', 30, '33344455566', '9BDAMX00000000005'),
('2026-11-05', '11:00', 30, '44455566677', '9BDAMX00000000012'),
('2026-11-15', '16:00', 45, '55566677788', '9BDAMX00000000006'),
(CURRENT_DATE + 1, '10:00', 30, '33344455566', '9BDAMX00000000001'),
(CURRENT_DATE + 3, '15:00', 40, '22233344455', '9BDAMX00000000010');
