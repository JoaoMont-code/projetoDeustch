package com.exemplo.projeto;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
public class RelatorioController {

    @Autowired
    private CerebroService cerebroService;

 

@GetMapping("/processar")
public String processar(@RequestParam String caminho) {
    // Aqui chamamos o serviço que executa o Python e a IA
    String resultadoDaIA = cerebroService.processarRelatorio(caminho);
    
    // Agora o navegador vai mostrar o diagnóstico em vez de apenas "Sucesso"
    return resultadoDaIA;
}}