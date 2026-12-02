create table turmas(
id serial primary key,
nome_turma varchar(100) not null,
ano_letivo int not null
);
create table aluno(
id serial primary key,
nome varchar(100) not null,
data_nascimento date not null,
turma_id int not null,
constraint fk_turma foreign key (turma_id) references turmas(id) on delete cascade
);