create table turno(
id serial primary key,
turno varchar(10) not null,
);
create table turma(
id serial primary key,
nome varchar(100) not null,
turno_id it not null,
constraint fk_turno foreign key (turno_id) references turno(id) on delete cascade
);
create table notas(
id serial primary key,
nota decimal(2,2) not null
);
create table disciplina(
id serial primary key,
nome varchar(100) not null,
carca_horaria int not null
);
create table aluno(
cpf varchar(18) primary key,
nome varchar(100) not null,
turno_id int not null,
constraint fk_turno foreign key (turno_id) references turno(id) on delete cascade,
nota_id int not null,
constraint fk_nota foreign key (nota_id) references nota(id) on delete cascade
);
create table matricula(
id serial primary key,
data_matricula date not null,
aluno_id int not null,
constraint fk_aluno foreign key (aluno_id) references aluno(id) on delete cascade
);    
create table curso(
id serial primary key,
nome varchar(100) not null,
aluno_id int not null,
constraint fk_aluno foreign key (aluno_id) references aluno(id) on delete cascade,
disciplina_id int not null,
constraint fk_disciplina foreign key (disciplina_id) references aluno(id) on delete cascade
);
create table ensalamento(
id serial primary key,
local_ensalamento varchar(100) not null,
turno_id int not null,
constraint fk_turno foreign key (turno_id) references turno(id) on delete cascade,
curso_id int not null,
constraint fk_curso foreign key (curso_id) references curso(id) on delete cascade
)
