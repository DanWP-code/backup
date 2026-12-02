create table clientes(
id serial primary key,
nome varchar(100) not null,
cpf varchar(18) unique not null
);
create table contas(
id serial primary key,
numero_conta int not null,
saldo decimal(8,2) not null,
cliente_id int not null,
constraint fk_cliente foreign key (cliente_id) references clientes(id) on delete cascade
);
create table transacao(
id serial primary key,
tipo varchar(50) not null,
valor decimal(8,2) not null,
data_hora varchar(20) not null,
conta_id int not null,
constraint fk_conta foreign key (conta_id) references contas(id) on delete cascade
)