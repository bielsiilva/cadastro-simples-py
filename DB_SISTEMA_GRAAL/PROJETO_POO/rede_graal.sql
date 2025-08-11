USE	rede_graal;

DROP TABLE IF EXISTS cliente, produto, estoque, mov_estoque, funcionario, caixa, venda, item_venda, nota_fiscal;

CREATE TABLE cliente (
	cpf VARCHAR(14) NOT NULL UNIQUE PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20),
    email VARCHAR(100)
) CHARACTER SET utf8mb4;

CREATE TABLE produto (
	id_produto INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    codigo_barra VARCHAR(50) NOT NULL UNIQUE,
    categoria VARCHAR(50),
    preco_unitario DECIMAL(10,2) NOT NULL
) CHARACTER SET utf8mb4;

CREATE TABLE estoque (
	id_estoque INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    quantidade_atual INT NOT NULL,
    id_produto INT NOT NULL,
    
    FOREIGN KEY (id_produto) REFERENCES produto(id_produto)
) CHARACTER SET utf8mb4;

CREATE TABLE mov_estoque (
	id_mov INT AUTO_INCREMENT PRIMARY KEY,
    tipo ENUM('entrada', 'saida') NOT NULL,
    quantidade INT NOT NULL,
    data_hora DATETIME NOT NULL,
    id_produto INT NOT NULL,
    
    FOREIGN KEY (id_produto) REFERENCES produto(id_produto)
) CHARACTER SET utf8mb4;

CREATE TABLE funcionario (
	id_func INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    login VARCHAR(50) NOT NULL UNIQUE,
    senha VARCHAR(200) NOT NULL
);

CREATE TABLE caixa (
	id_caixa INT AUTO_INCREMENT PRIMARY KEY,
    data_abertura DATETIME NOT NULL,
    valor_abertura DECIMAL(10,2) NOT NULL,
    data_fechamento DATETIME,
    valor_fechamento DECIMAL(10,2),
    id_func_abertura INT NOT NULL,
    
    FOREIGN KEY (id_func_abertura) REFERENCES funcionario(id_func)
) CHARACTER SET utf8mb4;


CREATE TABLE venda (
    id_venda INT AUTO_INCREMENT PRIMARY KEY,
    data_hora DATETIME NOT NULL,
    total DECIMAL(10,2) NOT NULL,
    forma_pagamento ENUM('dinheiro', 'cartao', 'pix') NOT NULL,
    id_caixa INT NOT NULL,
    id_func INT NOT NULL,
    id_cliente VARCHAR(14),

    FOREIGN KEY (id_caixa) REFERENCES caixa(id_caixa),
    FOREIGN KEY (id_func) REFERENCES funcionario(id_func),
    FOREIGN KEY (id_cliente) REFERENCES cliente(cpf)
) CHARACTER SET utf8mb4;


CREATE TABLE item_venda (
	id_item INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    quantidade INT NOT NULL,
    preco_unitario DECIMAL(10,2) NOT NULL,
    id_venda INT NOT NULL,
    id_produto INT NOT NULL,
    
    FOREIGN KEY (id_venda) REFERENCES venda(id_venda),
    FOREIGN KEY (id_produto) REFERENCES produto(id_produto)
) CHARACTER SET utf8mb4;

CREATE TABLE nota_fiscal (
	id_nota INT AUTO_INCREMENT PRIMARY KEY,
    data_emissao DATETIME NOT NULL,
    valor_total DECIMAL(10,2) NOT NULL,
	id_venda INT NOT NULL UNIQUE,
    cliente_cpf VARCHAR(14),
    
    FOREIGN KEY (id_venda) REFERENCES venda(id_venda),
    FOREIGN KEY (cliente_cpf) REFERENCES cliente(cpf)
) CHARACTER SET utf8mb4;

INSERT INTO funcionario VALUES (
	13, 'Gabriel', 'GABRIEL', '123'
);


	