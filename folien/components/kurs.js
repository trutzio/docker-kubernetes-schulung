// Gliederung des Kurses: Tage und Lektionen (Kapitel).
// Quelle für die Tag- und Lektions-Übersichtsfolien und die Fortschrittsleiste.
// Kapitelnummern zählen in jedem Tag ab 1, passend zu Kursskript und Skript-Ordnern.
// Ein Kapitel ist deshalb erst über Nummer und Titel eindeutig.

export const tage = [
  {
    nr: 1,
    titel: 'Docker',
    ziel: 'Petclinic läuft lokal in Containern, gestartet mit einem docker compose up',
    kapitel: [
      { nr: 1, titel: 'Docker Architektur', kern: 'Ein Container ist ein Prozess, keine kleine VM' },
      { nr: 2, titel: 'Docker Installation', kern: 'Werkbank einrichten, Petclinic läuft zum ersten Mal' },
      { nr: 3, titel: 'Docker Container', kern: 'Erzeugen, starten, hineinschauen, aufräumen' },
      { nr: 4, titel: 'Docker Netzwerke', kern: 'Petclinic trifft Postgres im eigenen Netzwerk' },
      { nr: 5, titel: 'Docker Image', kern: 'Das Petclinic-Image selbst bauen und verteilen' },
      { nr: 6, titel: 'Docker Volumes', kern: 'Daten, die den Container überleben' },
      { nr: 7, titel: 'Docker Compose', kern: 'Der ganze Stack deklarativ in einer Datei' },
      { nr: 8, titel: 'Docker Scout', kern: 'Wissen, was im eigenen Image steckt' },
    ],
  },
  {
    nr: 2,
    titel: 'Kubernetes Grundlagen',
    ziel: 'Der Compose-Stack zieht in einen k3s-Cluster um',
    kapitel: [
      { nr: 1, titel: 'Kubernetes Architektur', kern: 'Control Plane, Nodes und der Regelkreis' },
      { nr: 2, titel: 'Installation k3s und kubectl', kern: 'Ein eigener Cluster, ein eigener Namespace' },
      { nr: 3, titel: 'Pods', kern: 'Petclinic läuft zum ersten Mal im Cluster' },
      { nr: 4, titel: 'Deployments und ReplicaSets', kern: 'Selbstheilung, Skalierung, Rolling Update' },
      { nr: 5, titel: 'Services', kern: 'Stabile Adressen für flüchtige Pods' },
      { nr: 6, titel: 'ConfigMaps und Secrets', kern: 'Konfiguration getrennt von der Anwendung' },
      { nr: 7, titel: 'Persistent Volumes und StatefulSets', kern: 'Postgres mit Speicher, der Pods überlebt' },
      { nr: 8, titel: 'Probes und Ressourcen', kern: 'Kubernetes fragt nach und setzt Grenzen' },
      { nr: 9, titel: 'Ingress', kern: 'Ein Eingang mit Hostnamen für alle Anwendungen' },
    ],
  },
  {
    nr: 3,
    titel: 'Kubernetes Betrieb',
    ziel: 'Aus dem Demo-Stack wird ein betreibbares System',
    kapitel: [
      { nr: 1, titel: 'Helm', kern: 'Der ganze Stack als eigener Chart' },
      { nr: 2, titel: 'GitOps mit Flux', kern: 'Der Cluster folgt dem Git-Repository' },
      { nr: 3, titel: 'cert-manager', kern: 'HTTPS mit Zertifikaten ohne Handarbeit' },
      { nr: 4, titel: 'External Secrets', kern: 'Das Passwort verschwindet aus Git' },
      { nr: 5, titel: 'Infrastruktur als Code mit OpenTofu', kern: 'Eine ganze Umgebung aus Code' },
      { nr: 6, titel: 'Fazit', kern: 'Die Reise im Rückblick und der Weg weiter' },
    ],
  },
]

// Kapitelnummer aus dem Folienkopf, z. B. "5 · Docker Image" → 5
export function kapitelNr(kopf) {
  const m = String(kopf ?? '').match(/^\s*(\d+)/)
  return m ? Number(m[1]) : null
}

// Kapiteltitel aus dem Folienkopf, z. B. "5 · Docker Image" → "Docker Image"
export function kapitelTitel(kopf) {
  const m = String(kopf ?? '').match(/·\s*(.+?)\s*$/)
  return m ? m[1] : null
}

// Tag und Kapitel zum Folienkopf, über Nummer und Titel (die Nummer allein ist pro Tag)
export function finde(kopf) {
  const nr = kapitelNr(kopf)
  const titel = kapitelTitel(kopf)
  for (const tag of tage) {
    const kapitel = tag.kapitel.find((k) => k.nr === nr && k.titel === titel)
    if (kapitel) return { tag, kapitel }
  }
  return null
}

export const zweistellig = (n) => String(n).padStart(2, '0')
