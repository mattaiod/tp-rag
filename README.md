# TP — RAG hybride en Python

Le but : poser une question sur un livre et obtenir une réponse qui cite ses sources.

Tout ce dont vous avez besoin (la base de données Qdrant et les trois modèles d'IA) se lance avec **une seule
commande**, grâce à Docker. Vous n'avez qu'à coder le fichier `rag.py`.

---

## Étape 1 — Installer les trois logiciels (une seule fois)

### 1.1 Docker Desktop

Docker fait tourner Qdrant et les modèles dans des « conteneurs », sans rien installer d'autre.

**Windows**
1. Téléchargez Docker Desktop : https://www.docker.com/products/docker-desktop/ (bouton *Download for Windows*).
2. Lancez l'installateur. Laissez cochée la case **Use WSL 2** (si elle apparaît).
3. Redémarrez l'ordinateur si on vous le demande.
4. Ouvrez **Docker Desktop** (menu Démarrer) et acceptez les conditions. Attendez qu'il affiche **Engine running**
   en bas à gauche.
5. S'il affiche une erreur à propos de **WSL** : ouvrez **PowerShell en administrateur** (clic droit sur le menu
   Démarrer > Terminal (administrateur)), tapez `wsl --install`, redémarrez, puis rouvrez Docker Desktop.

**Mac**
1. Téléchargez Docker Desktop : https://www.docker.com/products/docker-desktop/ — choisissez **Apple Silicon**
   (Mac M1, M2, M3, M4) ou **Intel** (menu  > À propos de ce Mac, ligne « Puce » ou « Processeur »).
2. Ouvrez le fichier `.dmg` et glissez **Docker** dans **Applications**.
3. Lancez **Docker** depuis Applications et acceptez les conditions. Attendez que la baleine 🐳 en haut de l'écran
   arrête de bouger.

**Linux (Ubuntu)**
```
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER
```
Puis déconnectez-vous et reconnectez-vous.

**Vérifier** : ouvrez un terminal et tapez `docker --version`. Une version doit s'afficher.

### 1.2 Python 3.12

https://www.python.org/downloads/ — sous Windows, **cochez « Add python.exe to PATH »** au début de l'installation.

### 1.3 Git

https://git-scm.com/downloads (sur Mac, tapez `git --version` dans un terminal : le Mac propose de l'installer).

### Ouvrir un terminal

- **Windows** : menu Démarrer > tapez `PowerShell` > Entrée.
- **Mac** : Cmd + Espace > tapez `Terminal` > Entrée.
- **Linux** : Ctrl + Alt + T.

---

## Étape 2 — Récupérer le TP

Dans le terminal :

```
git clone https://github.com/mattaiod/tp-rag.git
cd tp-rag
```

---

## Étape 3 — Lancer Qdrant et les modèles

Docker Desktop doit être ouvert. Dans le terminal, dans le dossier `tp-rag` :

```
docker compose up
```

- **La première fois, c'est long** : Docker télécharge Qdrant et les trois modèles (plusieurs Go). Laissez faire.
- **Laissez ce terminal ouvert** pendant tout le TP : si vous le fermez, tout s'arrête.
- Pour tout arrêter à la fin : **Ctrl + C** dans ce terminal.

Ce qui tourne :

| Service | Rôle | Adresse |
|---|---|---|
| Qdrant | La base de données vectorielle | http://localhost:6333 |
| Interface de Qdrant | Voir vos données dans le navigateur | http://localhost:6333/dashboard |
| Embedding (Qwen3-Embedding) | Transforme un texte en vecteur | http://localhost:8101/v1/embeddings |
| Reranker (Qwen3-Reranker) | Note chaque passage par rapport à la question | http://localhost:8102/v1/rerank |
| LLM (Qwen3.5) | Écrit la réponse | http://localhost:8103/v1/chat/completions |

**Ordinateur modeste ?** Ouvrez le fichier `.env` et suivez les indications pour passer aux petits modèles, puis
relancez `docker compose up`. Avec le petit modèle d'embedding, mettez `DIMENSIONS = 1024` dans `rag.py`.

---

## Étape 4 — Préparer Python

Ouvrez un **deuxième terminal**, allez dans le dossier `tp-rag` (`cd tp-rag`), puis :

**Windows**
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

**Mac / Linux**
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`(.venv)` doit apparaître au début de la ligne du terminal. Si vous rouvrez un terminal plus tard, refaites
seulement la ligne `activate`.

---

## Étape 5 — Vérifier que tout marche

```
python verifier.py
```

Les quatre lignes doivent être ✅. Un ❌ au début est normal si les modèles se téléchargent encore : attendez,
puis relancez.

---

## Étape 6 — Coder

Ouvrez `rag.py` dans votre éditeur (VS Code par exemple). Les imports, les réglages et les outils
(`SentenceSplitter`, BM25, client Qdrant) sont prêts. Chaque fonction marquée **« À CODER »** explique **quoi
faire et pourquoi**. Codez-les dans l'ordre, en testant chacune.

| Étape | Fonction | Ce qu'elle fait |
|---|---|---|
| 1 | `decouper` | Découpe le livre en chunks de 512 tokens (15 % de chevauchement) |
| 2 | `embedding_dense` | Transforme chaque chunk en vecteur de 1536 nombres |
| 3 | `vecteurs_bm25` | Calcule le vecteur des mots (BM25) de chaque chunk |
| 4 | `ranger` | Range les chunks et leurs deux vecteurs dans Qdrant |
| 5 | `rechercher` | Recherche hybride : les 100 meilleurs chunks |
| 6 | `ajouter_voisins` | Ajoute à chaque chunk celui d'avant et celui d'après |
| 7 | `reranker` | Garde les 20 meilleurs passages |
| 8 | `repondre` | Le LLM répond en citant ses passages |

Puis :

```
python rag.py indexer livre.txt
python rag.py demander "Combien de jours Phileas Fogg a-t-il pour faire le tour du monde ?"
```

Le livre fourni (`livre.txt`) est *Le Tour du monde en quatre-vingts jours* de Jules Verne (Project Gutenberg).
Vous pouvez en prendre un autre, en PDF ou en .txt.

---

## En cas de souci

| Problème | Solution |
|---|---|
| `docker` n'est pas reconnu | Docker Desktop n'est pas installé ou pas ouvert : ouvrez-le et attendez « Engine running » |
| `port is already allocated` | Un autre programme utilise ce port : fermez-le, ou changez le premier nombre du port dans `docker-compose.yml` |
| `python` n'est pas reconnu | Windows : réinstallez Python en cochant « Add python.exe to PATH ». Mac : utilisez `python3` |
| Un ❌ dans `verifier.py` | Regardez le terminal de `docker compose up` : le modèle se télécharge peut-être encore |
| Tout est très lent | Passez aux petits modèles dans `.env` |
| Docker manque de mémoire | Docker Desktop > Settings > Resources : montez la mémoire (8 Go minimum conseillés) |
