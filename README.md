# 🎓 Système de Gestion des Étudiants (Django CRUD)

Ce projet est une application web complète développée avec le framework **Django** et une base de données **PostgreSQL**. Il permet de gérer efficacement les dossiers des étudiants (Inscription, Consultation, Modification, Suppression) dans un environnement sécurisé.

---

## 📑 Sommaire
1. [Présentation](#présentation)
2. [Fonctionnalités](#fonctionnalités)
3. [Technologies Utilisées](#technologies-utilisées)
4. [Architecture du Projet](#architecture-du-projet)
5. [Installation et Configuration](#installation-et-configuration)
6. [Aperçu de la Base de Données](#aperçu-de-la-base-de-données)

---

## 📝 Présentation
L'application est conçue pour simplifier les tâches administratives scolaires. Elle utilise une architecture **MVT (Model-View-Template)** pour séparer la logique métier de l'interface utilisateur. 

## ✨ Fonctionnalités

### 🔐 Authentification & Sécurité
- **Inscription (Signup)** : Création de nouveaux comptes utilisateurs via `UserCreationForm`.
- **Connexion (Login)** : Accès sécurisé à l'interface de gestion.
- **Déconnexion (Logout)** : Fermeture sécurisée de la session.
- **Protection des vues** : Utilisation du décorateur `@login_required` pour empêcher l'accès non autorisé aux données des étudiants.

### 🛠️ Opérations CRUD
- **Create** : Formulaire d'ajout pour enregistrer un nouvel étudiant (Nom, Prénom, Adresse, Téléphone).
- **Read** : Affichage dynamique de tous les étudiants dans un tableau moderne.
- **Update** : Mise à jour des informations d'un étudiant spécifique via son ID.
- **Delete** : Suppression d'un enregistrement avec une boîte de dialogue de confirmation.

### 🔍 Recherche & UI
- **Recherche en temps réel** : Filtrage instantané des étudiants par nom grâce à JavaScript.
- **Interface Responsive** : Design optimisé pour tous les écrans avec Bootstrap.

---

## 🛠️ Technologies Utilisées

- **Backend** : Python 3.10+, Django 4.x.
- **Base de données** : PostgreSQL (Interface pgAdmin 4).
- **Frontend** : HTML5, CSS3 (Google Fonts 'Inter', FontAwesome).
- **Framework CSS** : Bootstrap 3.4.
- **Scripting** : JavaScript / jQuery.

---

## 📂 Architecture du Projet

```text
GESTION_ETUDIANT/
│
├── app_etudiant/              # Application Django principale
│   ├── static/                # Fichiers CSS, images et scripts JS
│   ├── templates/             # Fichiers HTML (login, signup, retrive, update...)
│   ├── models.py              # Définition de la table Tbl_Etudiant
│   ├── views.py               # Logique des fonctions (CRUD + Auth)
│   └── urls.py                # Routes spécifiques à l'application
│
├── crud_etudiant/             # Configuration globale (Settings, WSGI, ASGI)
│   ├── settings.py            # Connexion PostgreSQL et Apps installées
│   └── urls.py                # Point d'entrée des URLs
│
└── manage.py                  # Script de gestion Django
