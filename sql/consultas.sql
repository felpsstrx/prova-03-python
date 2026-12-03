SELECT * FROM vw_estoque_disponivel;

SELECT * FROM vw_comissao_vendedor;

SELECT ve.num_venda, c.nome AS cliente, vd.nome AS vendedor, ve.valor_total
FROM venda ve
JOIN cliente c ON c.cpf = ve.cpf_cliente
JOIN vendedor vd ON vd.matricula = ve.matricula_vendedor;

SELECT td.data_test_drive, c.nome AS cliente, v.chassi
FROM test_drive td
JOIN cliente c ON c.cpf = td.cpf_cliente
JOIN veiculo v ON v.chassi = td.chassi;
