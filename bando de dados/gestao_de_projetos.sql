create table departamentos(
id serial primary key,
nome varchar(100) not null
);
create table projetos(
id serial primary key,
nome varchar(100) not null,
data_inicio date not null,
departamento_id int not null,
constraint fk_departamento foreign key (departamento_id) references departamentos(id) on delete cascade
);
create table funcionarios(
id serial primary key,
nome varchar(100) not null,
cargo varchar(100) not null,
departamento_id int not null,
constraint fk_departamento foreign key (departamento_id) references departamentos(id) on delete cascade
);
create table tarefas(
id serial primary key,
descricao varchar(100) not null,
prazo varchar(30) not null,
projeto_id int not null,
funcionario_id int not null,
constraint fk_projeto foreign key (projeto_id) references projetos(id) on delete cascade,
constraint fk_funcionario foreign key (funcionario_id) references funcionarios(id) on delete cascade

);