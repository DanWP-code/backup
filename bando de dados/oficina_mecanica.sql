create table clientes(
id serial primary key,
nome varchar(100) not null,
telefone int not null
);
create table veiculos(
id serial primary key,
placa varchar(8) not null,
modelo varchar(30) not null,
cliente_id int not null,
constraint fk_cliente foreign key (cliente_id) references clientes(id) on delete cascade
);
create table ordem_servico(
id serial primary key,
data_abertura date not null,
descricao varchar(100) not null,
valor decimal(8,2) not null,
veiculo_id int not null,
constraint fk_veiculo foreign key (veiculo_id) references veiculos(id) on delete cascade
)