from django.shortcuts import render
from django.http import HttpResponse

def pagina1(request):
    return HttpResponse("""
      
     <!DOCTYPE html>
     <html>
     <head>    
                        
        <title>  inicio </title>    
                                                            
    </head>
    <body>                    
                        
        
    <h1>Sistema Institucional Acadêmico</h1

    <p>Este mini sistema foi desenvolvido em Django para apresentar
    informações institucionais de forma simples e navegável.</p>

    <h2>Menu</h2>
    <ul>
        <li><a href="/sobre/">Sobre</a></li>
        <li><a href="/projetos/">Projetos da Instituição</a></li>
        <li><a href="/contato/">Contato</a></li>
    </ul>
        </body>               
    </html>
    """)  


def sobre(request):
    return HttpResponse("""
    <h1>Sobre o Projeto</h1>

    <p>Este projeto foi criado com o proposito de monitorar o meio ambiente
    .</p>

    <h2>Equipe</h2>
    <ul>
        <li> jose walisson</li>
        <li>Ana Clara Borges</li>
        <li>Aluno 2</li>
        <li>Aluno 3</li>
    </ul>

    <a href="/">Voltar para Home</a>
    """)


def projetos(request):
    return HttpResponse("""
    <h1>Projetos da Instituição</h1>

    <table border="1">
        <tr>
            <th>Projeto</th>
            <th>Descrição</th>
        </tr>
        <tr>
            <td>Sistema de Biblioteca</td>
            <td>Controle de empréstimo de livros</td>
        </tr>
        <tr>
            <td>Portal do Aluno</td>
            <td>Acesso a notas e disciplinas</td>
        </tr>
        <tr>
            <td>Gestão Ambiental</td>
            <td>Monitoramento de resíduos sólidos</td>
        </tr>
    </table>

    <br>
    <a href="/">Voltar para Home</a>
    """)


def contato(request):
    return HttpResponse("""
    <h1>Contato</h1>

    <p><strong>Email:</strong> contato@instituicao.com</p>
    <p><strong>Telefone:</strong> (81) 9957-7507</p>
    <p><strong>Instituição:</strong> faculdade </p>

    <h2>Desenvolvedores</h2>
    <ul>
        <li>Ana Clara Borges</li>
        <li>Aluno 2</li>
    </ul>

    <a href="/">Voltar para Home</a>
    """)

 
