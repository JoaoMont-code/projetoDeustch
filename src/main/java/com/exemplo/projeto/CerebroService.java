package com.exemplo.projeto;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

@Service
public class CerebroService {

    @Autowired
    private RelatorioRepository repository;

    public String processarRelatorio(String caminho) {
        // 1. Aqui você deve colocar a lógica que já tem para chamar o 'cerebro_ponte.py'
        // Vamos supor que a variável 'resultadoIA' guarde o texto que o Python devolveu
        String resultadoIA = "Diagnóstico Extraído: Infeção Respiratória (Husten/Fieber)"; 

        // 2. Criamos a entidade para salvar no banco de dados H2
        Relatoriola relatorio = new Relatoriola(); 
        relatorio.setAnaliseCompleta(resultadoIA); // Salva o diagnóstico real
        relatorio.setStatus("PROCESSADO");
        
        repository.save(relatorio);

        // 3. O PULO DO GATO: Retorne o resultado da IA, não a palavra "Sucesso"
        return resultadoIA; 
    }
}