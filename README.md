# Bella by Sobiella CRM Reference (Reflex)

Eigenstaendige, neu aufgebaute CRM-Referenz fuer ein Beauty-/Lash-Studio.

## Start

```bash
python -m reflex run
```

## Struktur

- `bella_crm_reference/state.py`: Zentrale State-/Business-Logik, CRUD, Beziehungen, Timeline, Persistenz
- `bella_crm_reference/views/`: Modulare UI je Pflichtmodul
- `bella_crm_reference/theme.py`: Design-Tokens (Petrol + Rose)
- `assets/logo.png`: Branding-Logo
- `data/crm_store.json`: Lokaler JSON-Datenspeicher

## Enthaltene Module

1. Dashboard (Metriken, heutige/naechste Termine, offene Rechnungen, Inventarwarnungen, Schnellaktionen)
2. Kundinnen (vollstaendiges CRUD, Detailkarte, Timeline)
3. Termine (vollstaendiges CRUD, Statuslogik, Rechnung direkt aus Termin)
4. Rechnungen (vollstaendiges CRUD, automatische Nummern `LW-20260413-001`, Statuspflege)
5. Inventar (vollstaendiges CRUD, Mindestbestand, Warnlogik, Bestandsanpassung)
6. Leistungen/Services (vollstaendiges CRUD, Dauer/Preis/Kategorie)
7. Timeline (global + kontextbezogen)
8. Einstellungen (Studio-Name, Rechnungs-Praefix, Basisfarben)

## Datenstrukturen

- `clients`: Karteikarten mit Kontaktdaten, Lash-Style, Notizen, Allergien, last/next appointment, open invoice
- `appointments`: Verknuepfung zu Kundin + Service, Datum/Uhrzeit, Preis, Status, Notiz, optional invoice link
- `invoices`: Rechnungsnummer, Kundin, optionaler Terminbezug, Betrag, Status, Notiz
- `inventory_items`: Produkt, Kategorie, Bestand, Mindestbestand, Einheit, Notiz
- `services`: Name, Dauer, Preis, Kategorie, Notiz
- `timeline`: Ereignisprotokoll mit Modul- und Datensatzbezug
- `settings`: Studio-Basiskonfiguration

## Umgesetzte Standards

- Klare Modul-Navigation mit 3-Spalten-Layout
- Konsequente Selected-State-Fuehrung (`selected_client`, `selected_appointment`, `selected_invoice`, `selected_inventory_item`, `selected_service`)
- Echte CRUD-Funktion in allen Hauptmodulen
- Loeschbestaetigung vor jedem Delete
- Direkte State- und UI-Aktualisierung nach jeder Aktion
- Nachvollziehbare Datenbeziehungen zwischen Kundin, Termin, Rechnung, Service
- Timeline-Ereignisse fuer wichtige Studio-Aktivitaeten
- Lokale Persistenz als Backup-Referenz (`data/crm_store.json`)
