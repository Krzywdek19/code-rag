# Code RAG

System RAG przeznaczony do analizy repozytoriów kodu źródłowego.

## Cel

System będzie umożliwiał:

- dodawanie lokalnych repozytoriów kodu,
- skanowanie i filtrowanie plików,
- wykrywanie i usuwanie sekretów,
- semantyczne dzielenie kodu na fragmenty,
- generowanie embeddingów,
- zapisywanie fragmentów w PostgreSQL z pgvector,
- hybrydowe wyszukiwanie kodu,
- prowadzenie rozmowy na temat architektury projektu,
- generowanie odpowiedzi ze ścieżkami plików i numerami linii.

## Architektura

Projekt wykorzystuje podział na warstwy:

- `api` – endpointy HTTP, DTO i walidacja,
- `application` – przypadki użycia i orkiestracja,
- `domain` – modele domenowe i interfejsy,
- `infrastructure` – baza danych, OpenAI, system plików i integracje.

## Status

Projekt znajduje się na etapie inicjalizacji MVP.

## Bezpieczeństwo

Analizowane repozytoria są traktowane jako niezaufane dane.

System nie będzie wykonywał kodu z analizowanych projektów ani wysyłał wykrytych sekretów do zewnętrznych modeli.