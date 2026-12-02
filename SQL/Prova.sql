create table turno(
id serial primary key,
turno varchar(15) not null
);
create table operador(
id serial primary key,
cpf varchar(18) unique not null,
nome varchar(100) not null,
turno_id int not null,
constraint fk_turno foreign key (turno_id) references turno(id) on delete cascade
);
create table maquina(
id serial primary key,
nome varchar(10) not null,
operador_id int not null,
constraint fk_operador foreign key (operador_id) references operador(id) on delete cascade
);
create table linha(
id serial primary key,
nome varchar(100),
maquina_id int not null,
constraint fk_maquina foreign key (maquina_id) references maquina(id) on delete cascade
);
create table ordem(
id serial primary key,
data_fabricacao date not null,
linha_id int not null,
constraint fk_linha foreign key (linha_id) references linha(id) on delete cascade
);
create table insumos(
id serial primary key,
nome varchar(50) not null,
valor_unitario decimal(8,2) not null
);
create table estoque(
id serial primary key,
quantidade int not null,
insumos_id int not null,
constraint fk_insumos foreign key (insumos_id) references insumos(id) on delete cascade
);
create table pedido_fabricacao(
id serial primary key,
estoque_id int not null,
constraint fk_estoque foreign key (estoque_id) references estoque(id) on delete cascade
);
create table fabricacao(
id serial primary key,
ordem_id int not null,
constraint fk_ordem foreign key (ordem_id) references ordem(id) on delete cascade,
pedido_fabricacao_id int not null,
constraint fk_pedido_fabricacao foreign key (pedido_fabricacao_id) references pedido_fabricacao(id) on delete cascade
)