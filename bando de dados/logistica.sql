create table motoristas(
id serial primary key,
nome varchar(100) not null,
cnh varchar(11) not null
);
create table veiculos(
id serial primary key,
placa varchar(8) not null,
modelo varchar(50) not null,
motorista_id int not null,
constraint fk_motorista foreign key (motorista_id) references motoristas(id) on delete cascade
);
create table encomenda(
id serial primary key,
codigo_rastreio varchar(100) not null,
peso decimal(4,2) not null,
veiculo_id int not null,
constraint fk_veiculo foreign key (veiculo_id) references veiculos(id) on delete cascade
)