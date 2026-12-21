---
title: "Community und Infrastruktur"
subtitle: "25 Jahre Freifunk"
lang: de
---

<!--
Modul 07 · Zielgruppe: Tech, intern (Community-Treffen, WCW, Tech-Konferenzen) · Dauer: ca. 8 Minuten
Langfassung: alle Folien. Kurzfassung: Folien mit {.kurz}.
Gliederung: siehe INHALTE.md, Abschnitt "Community und Infrastruktur".
Zahlen: aus der Freifunk-API aktuell halten (https://api.freifunk.net). Stand 12/2026: freifunk-karte.de zählt ~310 Communities und ~25.000 Knoten.
-->

## Viele Communities, keine Zentrale {.kurz}

- Jede Community ist unabhängig: eigener Name, eigene Firmware, eigene Regeln
- Kein Top-down, kein Dachverband, der Anweisungen gibt
- Was verbindet, sind Werte, Protokolle und gemeinsame Ressourcen

::: notes
Ca. 90 Sekunden.

Wer von außen kommt, denkt oft: Freifunk ist eine Organisation. Es ist keine. Es gibt keine Geschäftsführung und keine Zentrale, die Router verteilt oder Richtlinien erlässt.

Es gibt hunderte lokale Gruppen – Freifunk München, Freifunk Rheinland, Freifunk Nordwest, ein Dutzend Dörfer in Ostdeutschland –, die jede auf eigene Faust Netze bauen. Sie nennen sich unterschiedlich, benutzen unterschiedliche Firmware und machen eigene Treffen.

Verbindend sind drei Dinge: gemeinsame Werte (Modul 1), gemeinsame Protokolle (Modul 2), und gemeinsame Infrastruktur und Dienste, die wir uns teilen. Genau um Letzteres geht es in diesem Modul.
:::

## Wie das Netz heute dasteht {.kurz}

- Rund **300 Communities** in der Freifunk-API
- Über **25.000 aktive Knoten**
- Quelle: freifunk-karte.de / api.freifunk.net, Stand Ende 2026

::: notes
Ca. 60 Sekunden. Zahlen vor jedem Vortrag frisch aus der API ziehen.

Die Zahlen ändern sich dauernd – Knoten fallen aus, Communities kommen dazu. Statt eine alte Zahl zu zitieren, lieber kurz auf https://api.freifunk.net oder https://www.freifunk-karte.de nachschauen und hier aktuell halten.

Wichtig ist die Größenordnung: Tausende von Routern, hunderte von Gruppen, ohne dass irgendwer das angeordnet hätte. Das ist das Ergebnis von 25 Jahren dezentraler Arbeit.
:::

## Gemeinsame Ressourcen

- **Förderverein Freie Netzwerke e. V.** (seit 2003): Rechtsvertretung, Spenden, Presse
- **Freifunk Rheinland e. V.** und weitere regionale Vereine
- Geteilte Infrastruktur: Server, Upstream, Wissen

::: notes
Ca. 90 Sekunden.

Auch wenn es keine Zentrale gibt, gibt es Vereine, die Arbeit abnehmen, die einzelne Communities allein nicht stemmen können.

Der Förderverein Freie Netzwerke e. V. wurde 2003 gegründet, kurz nach dem Start von freifunk.net. Er vertritt Freifunk politisch und rechtlich, nimmt Spenden entgegen und ist Ansprechpartner für Presse und Behörden.

Der Freifunk Rheinland e. V. ist ein Beispiel für regionale Zusammenarbeit: mehrere Communities, die Server, Backbone und Know-how teilen.

Diese Struktur ist typisch für Freifunk: kein Top-down, sondern Communities, die sich freiwillig zusammenschließen, um gemeinsam etwas zu stemmen, das alleine nicht ginge.
:::

## Die Freifunk-API

- Ein gemeinsames JSON-Format für Community-Daten
- Jede Community beschreibt sich selbst: Standort, Kontakt, Firmware, Knotenzahl
- Darauf aufbauend: Karte, Feeds, Kalender, Firmware-Wizard

::: notes
Ca. 2 Minuten. Das ist die zentrale technische Folie für Tech-Publikum.

Die Idee ist einfach: Wenn es keine Zentrale gibt, braucht man trotzdem einen Weg, um zu wissen, wer überhaupt da ist. Die Freifunk-API ist ein offenes Format, in dem jede Community eine Datei über sich selbst pflegt: Name, Standort, Kontakt, Website, verwendete Firmware, Routing-Protokoll, Zahl der Knoten.

Diese Dateien werden auf api.freifunk.net gesammelt. Daraus baut man Werkzeuge, die dann für alle Communities funktionieren: die freifunk-karte.de, die alle Knoten auf einer Karte zeigt; aggregierte News-Feeds und Kalender; automatische Firmware-Updateserver.

Das Schöne daran: Es ist ein „Do-ocratie"-Ansatz. Niemand hat angeordnet, dass alle diese Datei pflegen. Aber weil der Nutzen so offensichtlich ist, machen fast alle mit. Das Format wurde auch international übernommen, für freie Netzwerke in anderen Ländern.
:::

## Dienste, die Communities teilen

- Karte: freifunk-karte.de
- Firmware: Updateserver, Image-Wizard, Firmware-Assistenten
- Monitoring: Knotenzahl, Uptime, Metriken pro Community
- News und Kalender über API-Feeds

::: notes
Ca. 90 Sekunden.

Konkret lohnt sich der Blick darauf, was auf der API aufbaut:

Karte: Die freifunk-karte.de zeigt alle Knoten, die in den API-Dateien mit Geodaten stehen – eine der nützlichsten Übersichten, die wir haben.

Firmware: Communities betreiben Updateserver, sodass Router automatisch neue Firmware-Versionen bekommen, ohne dass jemand Hand anlegen muss. Der Image-Wizard baut aus einem Formular die passende Firmware für euren Router.

Monitoring: Jede Community kann ihre Knoten überwachen und die Daten aus der API einlesen.

All das wäre für eine kleine Community allein kaum zu bauen. Weil das Format offen ist, nutzt es alle.
:::

## Treffen und Austausch

- **Wireless Community Weekend** am c-base in Berlin, jedes Jahr
- **Chaos Communication Congress und Camps**: vortragen, händische Gespräche, Infrastruktur bauen
- Community-Treffen überall im Land, meist regelmäßig

::: notes
Ca. 90 Sekunden.

Das Netz lebt von Menschen, die sich treffen.

Das Wireless Community Weekend findet seit Jahren am c-base in Berlin statt – dort, wo 2002 alles begann, bei den wöchentlichen Treffen im Hackerspace. Ein Wochenende lang kommen Leute aus ganz Europa zusammen, tauschen Hardware aus, bauen improvisierte Antennen und streiten über Routing-Protokolle.

Auf dem Chaos Communication Congress und den Camps gibt es Freifunk-Vorträge und-Workshops. Es ist auch der Ort, an dem internationale Communities sich kennenlernen – von Funkfeuer in Wien bis zu freien Netzen in Griechenland, Spanien oder Deutschland.

Und dann gibt es die lokalen Treffen: meist monatlich, meist in einem Hinterzimmer, oft mit einem Kasten Mate. Das ist der Ort, an dem neue Leute anfangen.
:::

## Mit internationalen Netzwerken verbinden

- Freifunk-API-Format wird auch in anderen Ländern genutzt
- Konferenzen wie die **Battle of the Mesh** verbinden Communities europaweit
- Google Summer of Code hat Freifunk-Projekte gefördert

::: notes
Ca. 60 Sekunden.

Freifunk ist ein deutscher Begriff, aber die Idee ist international. Das API-Format wird von freien Netzwerken in anderen Ländern übernommen. Die „Battle of the Mesh" bringt Mesh-Communities aus ganz Europa zusammen, um Routing-Protokolle in realer Umgebung zu vergleichen – das ist Technik-Treffen und Community-Treffen in einem.

Und über Programme wie den Google Summer of Code wurden immer wieder Freifunk-Projekte bezahlt entwickelt. Das zeigt: Diese Arbeit ist respektierte Open-Source-Arbeit, kein Hobby am Rand.
:::

## Wie man anfängt {.kurz}

- Lokale Community suchen: community.freifunk.net
- Keine Community da? API-Datei anlegen und anfangen
- Erste Router aufstellen, Treffen anberaumen

::: notes
Ca. 60 Sekunden. Überleitung zu Modul 05.

Für Tech-Leute ist der Einstieg einfach: Lokale Community finden, zu einem Treffen gehen, anfangen mitzumachen. Wenn es noch keine Community gibt, ist die API-Datei der erste Schritt – sie macht die Community sichtbar und verbindet sie mit dem Rest.

Damit wäre der Kreis geschlossen: Modul 05 erklärt, wie der Einstieg konkret aussieht.
:::