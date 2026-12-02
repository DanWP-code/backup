create table marca(
id serial primary key,
nome varchar(100) not null
);

create table produto(
id serial primary key,
nome varchar(100) not null,
preco_base decimal(8,2) not null,
marca_id int not null,
constraint fk_marca foreign key (marca_id) references marca(id) on delete cascade
);

create table cliente(
id serial primary key,
nome varchar(100) not null,
cpf varchar(18) unique not null
);
create table tamanho(
id serial primary key,
sigla varchar(5) not null
);

create table variante_produto(
id serial primary key,
produto_id int not null,
constraint fk_produto foreign key (produto_id) references produto(id) on delete cascade,
tamanho_id int not null,
constraint fk_tamanho foreign key (tamanho_id) references tamanho(id) on delete cascade,
cor varchar(20) not null,
quant_estoque int not null
);

create table pedido(
id serial primary key,
num_pedido int not null,
data date not null,
cliente_id int not null,
constraint fk_cliente foreign key (cliente_id) references cliente(id) on delete cascade
);

create table item_pedido(
id serial primary key,
pedido_id int not null,
constraint fk_pedido foreign key (pedido_id) references pedido(id) on delete cascade,
variante_id int not null,
constraint fk_variante foreign key (variante_id) references variante_produto(id) on delete cascade,
quantidade int not null,
preco_aplicado decimal(8,2)
)