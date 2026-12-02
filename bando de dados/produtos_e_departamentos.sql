create table departamentos(
id serial primary key,
nome varchar(100) not null
);
create table fornecedores(
id serial primary key,
razao_social varchar(100) not null,
cnpj varchar(18)
);
create table consulta(
data date not null,
nome varchar(100) not null,
preco decimal(8,2),
departamento_id int not null,
fornecedor_id int not null,
constraint fk_departamento foreign key (departamento_id) references departamentos(id) on delete cascade,
constraint fk_fornecedor foreign key (fornecedor_id) references fornecedores(id) on delete cascade
);