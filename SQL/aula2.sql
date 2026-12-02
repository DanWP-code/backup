create table mecanico(
    id serial primary key,
    nome_mecanico varchar(100) not null,
    especialidade varchar(50) not null
);
create table cliente(
    id serial primary key,
    nome_cliente varchar(100) not null,
    telefone varchar(20) not null unique
);
create table ordem_servico(
    id serial primary key,
    descricao_servico varchar(200) not null,
    valor_total decimal(10,2) check (valor_total >= 0) not null,
    cliente_id int not null,
    constraint fk_cliente foreign key (cliente_id) references cliente(id) on delete restrict,
    mecanico_id int not null,
    constraint fk_mecanico foreign key (mecanico_id) references mecanico(id) on delete restrict
);

insert into mecanico (nome_mecanico, especialidade) values ('Carlos Silva', 'Motor')
insert into mecanico (nome_mecanico, especialidade) values ('Roberto Souza')
insert into mecanico (nome_mecanico, especialidade) values 

insert into cliente (nome_cliente) values ('João Pedro'), ('Maria Oliveira'), ('Lucas Lima')
insert into cliente (telefone) values ('(47) 99991-1111'), ('(47) 99992-2222'), ('(47) 99993-3333')

insert into ordem_servico (descricao_servico, valor_total, cliente_id, mecanico_id) values ('Troca de Correia Dentada', 450, 1, 1)
insert into ordem_servico (descricao_servico, valor_total, cliente_id, mecanico_id) values ('Troca de Bateria e Alternador', 680, 2, 2)
insert into ordem_servico (descricao_servico, valor_total, cliente_id, mecanico_id) values ('Alinhamento e Balanceamento', 150, 3, 3)
insert into ordem_servico (descricao_servico, valor_total, cliente_id, mecanico_id) values ('Revisão de Injeção Eletrônica', 320, 1, 1)

update ordem_servico
set valor_total = 520
where = 1

update cliente
set telefone = '(47) 98888-4444'
where = 3

delete from ordem_servico
where = 3

delete from cliente
where = 3