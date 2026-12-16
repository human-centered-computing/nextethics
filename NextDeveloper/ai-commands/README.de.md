# KI-Befehle für NextDeveloper

[Englische Referenzfassung](README.md)

**Status:** Von Murat Delen als Arbeitsbefehle genehmigt. Dies ist weder ein NextCouncil-Beschluss noch eine Freigabe für den Produktivbetrieb.

## Erledigt / Offen

**Auslöser:** „Bitenler kalanlar“, „Completed / Remaining“ oder eine gleichbedeutende Anfrage.

Stand und Belege prüfen. Einen kurzen Bericht erstellen: **✅ Erledigt** (nur verifizierte Ergebnisse, ein Satz und direkter Link je Eintrag; Localhost, Test und Produktion unterscheiden; echte Localhost-Seite statt temporärem Prüfport) und **⏳ Offen** (Lücke, nächste Prüfung, nötige Entscheidung und gegebenenfalls Link zu Entwurf oder Aufgabe, ohne diese als verifiziert auszugeben). Kurze Überschriften und aussagekräftige Links verwenden; keine Wiederholungen, rohen Terminalausgaben, erfundenen Prozentzahlen, privaten Daten oder Zugangsdaten. Links nicht erraten, fehlende Prüfungen oder nicht erfolgte Bereitstellungen nennen. Der Bericht genehmigt, veröffentlicht, merged und deployt nichts.

## An GitHub senden

**Auslöser:** „github gönder“ ohne „onaylı“ oder „ön onaylı“.

Nur ausdrücklich zur Veröffentlichung genehmigte und klar abgegrenzte Änderungen ins richtige Repository und auf den richtigen Arbeitsbranch pushen. Gegebenenfalls PR öffnen oder aktualisieren. **Nicht in den Standardbranch mergen.** Fremde Änderungen, Geheimnisse und private Unterlagen ausschließen. Unklaren Umfang oder blockierende Schutzregeln melden. Branch oder PR verlinken; nicht deployen.

## Mit Genehmigung an GitHub senden

**Auslöser:** „github gönder onaylı“ oder „github gönder ön onaylı“.

Frühere ausdrückliche Genehmigung einschließlich exakter Änderungen, Repository, Standardbranch und erlaubter Schritte prüfen. Nur veröffentlichen, was für Push und Merge genehmigt wurde. Vorhandenen PR nutzen oder eigenen Branch und PR anlegen. Den geprüften Stand erst nach den Pflichtprüfungen und Reviews im regulären Verfahren mergen. Fremde Änderungen, Geheimnisse und private Daten ausschließen; Schutz und Reviews nie umgehen. Anhalten und Hindernis melden, wenn die Genehmigung nicht greift, Umfang oder geprüfter Stand sich änderte, Prüfungen fehlschlagen oder der Merge unerwartet deployen würde. PR-Link, Merge-Ergebnis und Hindernisse getrennt melden. Der Merge erlaubt keinen Produktivrollout.

## Auf Localhost zeigen

**Auslöser:** „localhost göster“.

Vorbereitete Änderung im zuständigen Git-Checkout unter `YERELDOSYA/Human Centered Computing/İLGİLİDOKÜMAN` anwenden und vorhandene Nutzeränderungen erhalten. Prüfungen durchführen, lokales Docker-Image aus diesem Checkout bauen und nur betroffene lokale Dienste aktualisieren. Seite oder API verifizieren und direkt auf die Localhost-Adresse verlinken. Bei Fehlern Hindernis melden; weder eine alte Seite noch einen temporären Prüfport als Ergebnis ausgeben. Kein GitHub-Push, Merge oder Produktivdeploy.

## Nicht genehmigte, unwirksame Vorschläge

- **ND-PROP-001:** Erwartete Route, Berechtigung, Verfügbarkeit und wichtigste UI-Aktion vergleichen. Ein Health-Check oder HTTP 401 beweist keinen erfolgreichen Ablauf. Unbekanntes benennen und Farben durch Statustext ergänzen.
- **ND-PROP-002:** Genau eine maßgebliche gespeicherte Projektphase. Navigation und Entwürfe ändern oder genehmigen sie nicht. Nur mit ausdrücklichem, berechtigtem und versionsbewusstem Speichern ändern.
- **ND-PROP-003:** Erste Maskierung und Prüfbeleg zusammenhalten, nur eine Kopie bearbeiten, jedes erzeugte Token einmal behalten. Mit synthetischen Daten testen und nie echte Daten protokollieren.

## Bericht geben · `rapor ver`

Aktuelle Arbeit kurz gliedern: Erledigt, Offen und Als Nächstes. Verifizierte Ergebnisse verlinken; nächste Schritte nicht als erledigt darstellen.

## Freigaben prüfen

- `onay`: Nur ausstehende Entscheidungen einzeln mit Zustimmen, Ablehnen und Zurückstellen anzeigen. Aktion, Umfang und Ziel nennen; auf die Antwort warten.
- `onay listele`: Offene Entscheidungen zusammenfassen, ohne Freigabe zu speichern oder etwas auszuführen.

Wenn der Vorgang es erlaubt, eine kurze Freigabekarte mit Schaltflächen nutzen: Aktion, Umfang, Ziel und wesentliche Folge. Zustimmen, Ablehnen und Zurückstellen getrennt halten; erforderliche Bestätigungen bleiben bestehen.
