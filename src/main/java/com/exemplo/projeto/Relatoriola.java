package com.exemplo.projeto;

import jakarta.persistence.*;
import lombok.Data;

@Entity
@Data
public class Relatoriola {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(columnDefinition = "TEXT")
    private String analiseCompleta;

    private String status;
}