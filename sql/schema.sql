CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    senha_hash VARCHAR(255) NOT NULL,
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE filial (
    cod_filial SERIAL PRIMARY KEY,
    nome VARCHAR(80) NOT NULL,
    endereco VARCHAR(150),
    cidade VARCHAR(60),
    telefone VARCHAR(15)
);

CREATE TABLE marca (
    cod_marca SERIAL PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    pais_origem VARCHAR(50)
);

CREATE TABLE modelo (
    cod_modelo SERIAL PRIMARY KEY,
    nome VARCHAR(60) NOT NULL,
    categoria VARCHAR(30),
    motorizacao VARCHAR(40),
    tipo_combustivel VARCHAR(20),
    cod_marca INT NOT NULL,
    FOREIGN KEY (cod_marca) REFERENCES marca(cod_marca)
);

CREATE TABLE veiculo (
    chassi CHAR(17) PRIMARY KEY,
    placa CHAR(7) UNIQUE,
    cor VARCHAR(30),
    ano_fabricacao SMALLINT,
    ano_modelo SMALLINT,
    quilometragem INT DEFAULT 0,
    situacao VARCHAR(10),
    preco_venda DECIMAL(12,2) NOT NULL,
    cod_modelo INT NOT NULL,
    cod_filial INT NOT NULL,
    usuario_id INT NOT NULL,
    FOREIGN KEY (cod_modelo) REFERENCES modelo(cod_modelo),
    FOREIGN KEY (cod_filial) REFERENCES filial(cod_filial),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    CHECK (situacao IN ('novo', 'seminovo'))
);

CREATE TABLE cliente (
    cpf CHAR(11) PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    data_nascimento DATE,
    telefone VARCHAR(15),
    email VARCHAR(100),
    endereco VARCHAR(150)
);

CREATE TABLE vendedor (
    matricula INT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf CHAR(11) UNIQUE,
    data_admissao DATE,
    salario DECIMAL(10,2),
    percentual_comissao DECIMAL(4,2),
    cod_filial INT NOT NULL,
    FOREIGN KEY (cod_filial) REFERENCES filial(cod_filial)
);

CREATE TABLE venda (
    num_venda SERIAL PRIMARY KEY,
    data_venda DATE NOT NULL,
    valor_total DECIMAL(12,2) NOT NULL,
    desconto DECIMAL(12,2) DEFAULT 0,
    forma_pagamento VARCHAR(20),
    cpf_cliente CHAR(11) NOT NULL,
    matricula_vendedor INT NOT NULL,
    FOREIGN KEY (cpf_cliente) REFERENCES cliente(cpf),
    FOREIGN KEY (matricula_vendedor) REFERENCES vendedor(matricula)
);

CREATE TABLE item_venda (
    chassi CHAR(17) PRIMARY KEY,
    num_venda INT NOT NULL,
    valor_negociado DECIMAL(12,2) NOT NULL,
    FOREIGN KEY (chassi) REFERENCES veiculo(chassi),
    FOREIGN KEY (num_venda) REFERENCES venda(num_venda)
);

CREATE TABLE financiamento (
    cod_financiamento SERIAL PRIMARY KEY,
    banco VARCHAR(60),
    num_parcelas SMALLINT,
    valor_parcela DECIMAL(10,2),
    taxa_juros DECIMAL(5,2),
    valor_entrada DECIMAL(12,2),
    num_venda INT NOT NULL UNIQUE,
    FOREIGN KEY (num_venda) REFERENCES venda(num_venda)
);

CREATE TABLE test_drive (
    cod_test_drive SERIAL PRIMARY KEY,
    data_test_drive DATE NOT NULL,
    hora TIME,
    duracao_min SMALLINT,
    cpf_cliente CHAR(11) NOT NULL,
    chassi CHAR(17) NOT NULL,
    FOREIGN KEY (cpf_cliente) REFERENCES cliente(cpf),
    FOREIGN KEY (chassi) REFERENCES veiculo(chassi)
);

INSERT INTO filial (nome, endereco, cidade, telefone) VALUES
('AutoMax Centro', 'Av. Fernandes Lima, 1500', 'Maceió', '8232150001'),
('AutoMax Jatiúca', 'Av. Álvaro Otacílio, 3200', 'Maceió', '8232150002');

INSERT INTO marca (nome, pais_origem) VALUES
('Toyota', 'Japão'), ('Honda', 'Japão');

INSERT INTO modelo (nome, categoria, motorizacao, tipo_combustivel, cod_marca) VALUES
('Corolla', 'Sedan', '2.0', 'Flex', 1),
('Hilux', 'Picape', '2.8', 'Diesel', 1),
('Civic', 'Sedan', '2.0', 'Flex', 2);

CREATE VIEW vw_estoque_disponivel AS
SELECT v.chassi, ma.nome AS marca, mo.nome AS modelo, v.cor,
  v.ano_modelo, v.situacao, v.quilometragem, v.preco_venda, f.nome AS filial
FROM veiculo v
JOIN modelo mo ON mo.cod_modelo = v.cod_modelo
JOIN marca ma ON ma.cod_marca = mo.cod_marca
JOIN filial f ON f.cod_filial = v.cod_filial
LEFT JOIN item_venda iv ON iv.chassi = v.chassi
WHERE iv.chassi IS NULL;

CREATE VIEW vw_comissao_vendedor AS
SELECT vd.matricula, vd.nome AS vendedor,
  COUNT(ve.num_venda) AS qtd_vendas,
  COALESCE(SUM(ve.valor_total), 0) AS total_vendido,
  ROUND(COALESCE(SUM(ve.valor_total), 0)
  * vd.percentual_comissao / 100, 2) AS comissao
FROM vendedor vd
LEFT JOIN venda ve ON ve.matricula_vendedor = vd.matricula
GROUP BY vd.matricula, vd.nome, vd.percentual_comissao;
