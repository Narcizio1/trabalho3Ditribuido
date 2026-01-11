import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.Scanner;

public class ClienteAcademia {

    private static final String BASE_URL = "http://127.0.0.1:8000";
    private static final HttpClient client = HttpClient.newHttpClient();
    private static final Scanner scanner = new Scanner(System.in);

    private static void sendPost(String url) {
        try {
            HttpRequest request = HttpRequest.newBuilder()
                    .uri(URI.create(url))
                    .POST(HttpRequest.BodyPublishers.noBody())
                    .build();

            HttpResponse<String> response =
                    client.send(request, HttpResponse.BodyHandlers.ofString());

            System.out.println("Resposta:");
            System.out.println(response.body());

        } catch (Exception e) {
            System.out.println("Erro: " + e.getMessage());
        }
    }

    private static void sendGet(String url) {
        try {
            HttpRequest request = HttpRequest.newBuilder()
                    .uri(URI.create(url))
                    .GET()
                    .build();

            HttpResponse<String> response =
                    client.send(request, HttpResponse.BodyHandlers.ofString());

            System.out.println("Resposta:");
            System.out.println(response.body());

        } catch (Exception e) {
            System.out.println("Erro: " + e.getMessage());
        }
    }

    private static void criarAluno() {
        System.out.print("Nome do aluno: ");
        String nome = scanner.nextLine();

        System.out.print("Idade: ");
        int idade = Integer.parseInt(scanner.nextLine());

        String url = BASE_URL + "/alunos/?nome=" + nome + "&idade=" + idade;
        sendPost(url);
    }

    private static void listarAlunos() {
        sendGet(BASE_URL + "/alunos/");
    }

    private static void listarTreinosAluno() {
        System.out.print("ID do aluno: ");
        int alunoId = Integer.parseInt(scanner.nextLine());

        sendGet(BASE_URL + "/alunos/" + alunoId + "/treinos");
    }

    private static void criarInstrutor() {
        System.out.print("Nome do instrutor: ");
        String nome = scanner.nextLine();

        System.out.print("Especialidade: ");
        String esp = scanner.nextLine();

        String url = BASE_URL + "/instrutores/?nome=" + nome + "&especialidade=" + esp;
        sendPost(url);
    }

    private static void listarInstrutores() {
        sendGet(BASE_URL + "/instrutores/");
    }

    private static void alunoCriaTreino() {
        System.out.print("ID do aluno: ");
        int alunoId = Integer.parseInt(scanner.nextLine());

        System.out.print("Nome do treino: ");
        String nome = scanner.nextLine();

        System.out.print("Descrição: ");
        String desc = scanner.nextLine();

        String url = BASE_URL + "/treinos/aluno/" + alunoId +
                "?nome=" + nome + "&descricao=" + desc;

        sendPost(url);
    }

    private static void instrutorCriaTreinoParaAluno() {
        System.out.print("ID do instrutor: ");
        int instrutorId = Integer.parseInt(scanner.nextLine());

        System.out.print("ID do aluno: ");
        int alunoId = Integer.parseInt(scanner.nextLine());

        System.out.print("Nome do treino: ");
        String nome = scanner.nextLine();

        System.out.print("Descrição: ");
        String desc = scanner.nextLine();

        String url = BASE_URL + "/treinos/instrutor/" + instrutorId +
                "/aluno/" + alunoId +
                "?nome=" + nome + "&descricao=" + desc;

        sendPost(url);
    }

    private static void listarTreinos() {
        sendGet(BASE_URL + "/treinos/");
    }

    private static void menu() {
        System.out.println("\n=== Cliente Academia (Java) ===");
        System.out.println("1 - Criar aluno");
        System.out.println("2 - Listar alunos");
        System.out.println("3 - Listar treinos de um aluno");
        System.out.println("4 - Criar instrutor");
        System.out.println("5 - Listar instrutores");
        System.out.println("6 - Aluno cria treino");
        System.out.println("7 - Instrutor cria treino para aluno");
        System.out.println("8 - Listar todos os treinos");

        System.out.println("0 - Sair");
    }

    public static void main(String[] args) {
        while (true) {
            menu();
            System.out.print("\nEscolha: ");
            String op = scanner.nextLine();

            switch (op) {
                case "1" -> criarAluno();
                case "2" -> listarAlunos();
                case "3" -> listarTreinosAluno();
                case "4" -> criarInstrutor();
                case "5" -> listarInstrutores();
                case "6" -> alunoCriaTreino();
                case "7" -> instrutorCriaTreinoParaAluno();
                case "8" -> listarTreinos();
                case "0" -> {
                    System.out.println("Encerrando cliente.");
                    return;
                }
                default -> System.out.println("Opção inválida.");
            }
        }
    }
}
