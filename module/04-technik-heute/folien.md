---
title: "Technik heute"
subtitle: "25 Jahre Freifunk"
lang: de
---

<!--
Modul 04 · Zielgruppe: Tech · Dauer: ca. 11 Minuten
Kurzfassung: Folien mit {.kurz} (ca. 4 Minuten).
Stand der Fakten: Dezember 2026 (Gluon 2026.1). Versionsnummern vor dem Vortrag prüfen.
Bewusst nur das, was für viele Communities gilt. Wo sich Communities unterscheiden, sagt die Folie das.
Voraussetzung: Modul 02 "Wie es funktioniert" (Mesh, Backbone) ist bekannt.
-->

## Was heute im Router steckt {.kurz}

- **OpenWrt** als Unterbau, Freifunk-Software obendrauf
- **Gluon**: das Firmware-Framework der meisten deutschen Communities
- Andere Wege gibt es auch, z. B. Berlin mit der **Falter-Firmware** auf Vanilla-OpenWrt
- Jede Community baut ihre eigenen Images, mit eigener Konfiguration

::: notes
Ca. 75 Sekunden.

Der Router im Fenster ist ein normaler Consumer-Router, nur mit anderer Firmware. Die Basis ist fast überall OpenWrt, also ein Linux für Router.

Gluon ist ein Framework, mit dem Communities aus OpenWrt fertig vorkonfigurierte Images für öffentliche Mesh-Netze bauen. Gluon ist keine fertige Firmware. Jede Community liefert deshalb ihr eigenes Image mit eigenen Einstellungen, Domänen und Servern aus.

Es gibt auch andere Wege: Freifunk Berlin zum Beispiel baut mit „Falter“ auf nahezu unverändertem OpenWrt und einem eigenen Paket-Feed auf.

Für Tech-Publikum gern ergänzen: Das ist ein Grund, warum „die Freifunk-Technik“ nicht in einem einzigen Satz zu beschreiben ist. Die nächsten Folien zeigen die Muster, die sich wiederholen.
:::

## Und es bewegt sich

- **Gluon 2026.1**: OpenWrt 25.12, Linux 6.12, batman-adv 2025.4
- OpenWrt 25.12 nutzt **apk** statt opkg
- Tunneldigger-Support wurde mit Gluon 2025.1 entfernt
- Neue Hardware kommt laufend dazu, Altgeräte fallen raus

::: notes
Ca. 60 Sekunden. Nur für Tech-Publikum, sonst weglassen.

Zum Stand Dezember 2026: Gluon 2026.1 basiert auf dem OpenWrt-25.12-Zweig, nutzt Linux 6.12 und batman-adv 2025.4. Updates werden nur von Version 2023.2 an unterstützt. Communities müssen also regelmäßig nachziehen.

Ein Detail, das Administratoren spüren: OpenWrt 25.12 hat den Paketmanager gewechselt, von opkg zu apk. In der Gluon-Konfiguration einer Community heißt der entsprechende Abschnitt deshalb jetzt anders.

Tunneldigger, ein L2TP-basiertes Mesh-VPN, ist in Gluon 2025.1 weggefallen. Dazu gleich mehr.

Tipp: Vor dem Vortrag die Zahlen auf gluon.readthedocs.io gegenprüfen, hier ändert sich vieles pro Jahr.
:::

## Mesh auf Layer 2: ein großer virtueller Switch {.kurz}

- **batman-adv** verbindet Router so, als hingen alle am selben Switch
- Ein gemeinsames Netz, Geräte wechseln ohne Unterbrechung von Router zu Router
- WLAN-Mesh meist über **802.11s**
- Große Netze werden in mehrere **Domänen** geteilt

::: notes
Ca. 90 Sekunden. Das ist das Standardmuster vieler Gluon-Communities.

B.A.T.M.A.N. advanced arbeitet in der Ebene 2, also unterhalb von IP. Aus Sicht der Endgeräte sieht das Netz aus wie ein einziger riesiger Switch. Das hat einen großen Vorteil: Roaming funktioniert „einfach so“, ein Handy kann mit demselben IP-Netz zwischen zwei Routern wechseln.

Der Preis: In einem Layer-2-Netz landen Broadcasts und Multicasts überall. Das lässt sich nicht beliebig vergrößern. Deshalb teilen größere Communities ihr Gebiet in Domänen auf, mit eigenen Gateways und eigenen Adressbereichen. Neuere batman-adv-Versionen helfen außerdem, Multicast gezielter zu verteilen, statt alles zu fluten.

Das WLAN-Mesh selbst läuft heute meist über den Standard 802.11s. Die älteren Ad-hoc-Verbindungen (IBSS) verschwinden zunehmend, manche Communities haben sie schon abgeschaltet.
:::

## Mesh auf Layer 3: Routing statt Brücke

- Jedes Gebiet bekommt ein eigenes IP-Netz
- **Routing-Daemons** wie Babel oder OLSR verteilen die Routen
- Das Netz skaliert besser, Roaming ist dafür aufwendiger
- Beispiel: das Berliner Backbone mit **babeld**

::: notes
Ca. 75 Sekunden.

Die Alternative zur großen Brücke ist klassisches Routing. Jedes Gebiet hat sein eigenes Subnetz, und Routing-Daemons verteilen, welches Netz wo erreichbar ist. Babel ist ein Distance-Vector-Protokoll (RFC 6126), OLSR eines mit Link-State. Das eigentliche Weiterleiten übernimmt der Linux-Kernel, der Daemon tauscht nur die Informationen aus.

Die Vorteile: Es skaliert besser, und es gibt keine riesige Broadcast-Domäne. Der Nachteil: Subnetze müssen verteilt werden, und Roaming für Endgeräte ist nicht mehr automatisch.

In Berlin ist das Backbone so organisiert: Jeder Standort ist eine eigene Layer-2-Domäne, und die Standorte sind untereinander per Layer-3-Routing mit babeld verbunden. Auch andere Communities nutzen Babel in ihrem Backbone.

Wichtig für die Einordnung: Das eine ist nicht „richtig“ und das andere „falsch“. Communities haben sich je nach Größe, Gelände und Geschichte entschieden.
:::

## Mesh-VPN: Inseln verbinden, Verkehr bündeln

- Routerinseln werden über das Internet zu einem Netz verbunden
- Die Router bauen verschlüsselte Tunnel zu **Gateways** der Community auf
- Heute meist **WireGuard**, oft noch **fastd**
- Ein „Peer-Selector“ verteilt die Router auf die verfügbaren Gateways

::: notes
Ca. 90 Sekunden. Das ist die Folie, die am meisten erklärt, warum Freifunk-Netze so aussehen, wie sie aussehen.

Nicht jeder Router sieht einen anderen per Funk. Ein Mesh-VPN verbindet deshalb lokale Meshes über das Internet. Jeder Router baut einen Tunnel zu einem Gateway der Community auf. Gluon unterstützt dafür zwei Verfahren: fastd, ein schlanker Userspace-Daemon, und WireGuard, ein Tunnel im Kernel mit hohem Durchsatz. Bei WireGuard transportiert VXLAN den Layer-2-Verkehr von batman-adv.

Eine Besonderheit: WireGuard kennt nur feste Gegenstellen. Gluon löst das mit einem Peer-Selector. Jeder Router wählt zufällig ein Gateway, probiert die Verbindung und geht bei Misserfolg zum nächsten. So verteilt sich die Last, und ein ausgefallenes Gateway blockiert niemanden.

Ein Nebeneffekt: Bei den meisten Communities verlässt der Internetverkehr der Nutzenden das Netz über die Gateways und nicht über den Anschluss der Person, die den Router aufgestellt hat. Historisch war das ein wichtiger Grund, als die Störerhaftung noch galt (mehr dazu in Modul 06). Bei vielen Communities läuft es bis heute so.

Optional für Tech-Publikum: Für den Umstieg bringt Gluon eine Schlüsselableitung mit (gluon-mesh-vpn-key-translate). Aus einem vorhandenen fastd-Schlüssel entsteht der passende WireGuard-Schlüssel, und niemand muss einen neuen eintragen.
:::

## Backbone: Standorte per Richtfunk verbinden

- Standorte auf Dächern und Türmen, verbunden per **Richtfunk**
- Knoten mit OpenWrt und Open-Source-Routing
- Konfiguration wird zentral verwaltet, z. B. mit **Ansible**
- Bei Ausfall suchen die Daten einen anderen Weg

::: notes
Ca. 75 Sekunden. Hier passt ein Foto eines echten Standorts aus der eigenen Community.

Das Backbone ist die Autobahn des Netzes. Dachstandorte und Türme werden per Richtfunk über Kilometer verbunden. Berlin baut sein Backbone seit Jahren auf Richtfunk auf, und die Knoten werden dort mit Ansible aus einem Git-Repository konfiguriert.

Wichtig ist das Prinzip Redundanz: Ist jeder Standort an mindestens zwei andere angebunden, fällt bei einem Ausfall nicht das ganze Netz aus. Das ist derselbe Gedanke wie beim Mesh im Kleinen.

Das ist auch eine Gemeinschaftsleistung: Standorte müssen gefunden, verhandelt, installiert und gewartet werden. Technik ist da nur ein Teil der Arbeit.
:::

## Uplinks und Peering: Freifunk im Internet {.kurz}

- Gateways geben den Verkehr an das globale Internet weiter
- Manche Communities betreiben ein eigenes autonomes System mit **BGP**
- Der **ICVPN** verbindet Communities untereinander
- Mehrere Uplinks machen unabhängiger von einem einzelnen Anbieter

::: notes
Ca. 75 Sekunden.

Irgendwo muss der Verkehr ins Internet. Das geschieht an den Gateways, und die brauchen Uplinks, also Anbindungen an Netzbetreiber oder Rechenzentren.

Einige Communities und Vereine gehen den Weg bis zum Ende: Sie betreiben ein eigenes Backbone mit eigenem autonomen System und sprechen BGP mit ihren Upstreams und Peering-Partnern. Das entspricht dem, was auch kleine Internetanbieter tun, nur gemeinnützig.

Außerdem gibt es den ICVPN, ein VPN zwischen Communities, über das sie sich per BGP austauschen. So erreichen sich Freifunk-Netze direkt, ohne den Umweg über das öffentliche Internet.

Für die Einordnung des Publikums: Ob eine Community das selbst macht oder bei einem größeren Verein „mitläuft“, ist unterschiedlich. Das ist ein gutes Beispiel für die Unabhängigkeit der Communities (siehe Modul 07).
:::

## Rundherum: Updates, Karten, Daten

- **Autoupdater**: Router holen signierte Firmware-Updates selbst
- **Karten** (z. B. Meshviewer) zeigen Knoten und Verbindungen
- Die **Freifunk-API** sammelt Community-Metadaten für Karte und Apps
- Wiki, Foren und Chat: Dokumentation und Hilfe von Menschen für Menschen

::: notes
Ca. 60 Sekunden.

Ohne Betrieb funktioniert Technik nicht. Tausende Router lassen sich nicht von Hand aktualisieren. Gluon bringt deshalb einen Autoupdater mit, der Updates von Mirror-Servern der Community holt, und in Berlin gibt es einen ähnlichen Mechanismus für Falter.

Karten und Statistik zeigen, was im Netz los ist, und helfen beim Fehlersuchen. Die Freifunk-API sammelt standardisierte Metadaten der Communities. Daraus entstehen die gemeinsame Karte und weitere Anwendungen (mehr dazu in Modul 07).

Und was man nicht automatisieren kann, löst die Community: Wiki-Artikel, Foren, Chats, Treffen. Wer technisch einsteigen will, findet dort die meisten Antworten.
:::

## Es gibt nicht die eine Freifunk-Technik

- **Firmware**: Gluon-Images oder Vanilla-OpenWrt mit Paket-Feed
- **Mesh**: Layer 2 mit batman-adv oder Layer 3 mit Routing-Daemons
- **Anbindung**: Mesh-VPN zu Gateways oder Backbone zwischen Standorten
- Meist ein **Mix** aus mehreren Mustern

::: notes
Ca. 60 Sekunden. Gute Folie für Fragen.

Das sind keine Gegensätze, sondern Schwerpunkte. Viele Communities mischen: ein Layer-2-Mesh in der Nachbarschaft, ein Layer-3-Backbone dazwischen, ein VPN für entlegene Router.

Die Unterschiede zeigen auch die Stärke von Freifunk: Jede Community entscheidet selbst, was zu ihr passt. Wer mitmachen will, sollte deshalb zuerst bei der Community vor Ort nachfragen, welche Firmware und welche Geräte sie unterstützt (siehe Modul 05).
:::
