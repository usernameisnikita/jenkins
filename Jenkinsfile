pipeline {
    agent any

    stages {

        stage('Clone Repo') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/usernameisnikita/jenkins'
            }
        }

        stage('Install Python Check') {
            steps {
                bat """
                python --version
                """
            }
        }

        stage('Create Baseline') {
            steps {
                bat """
                python baseline.py
                """
            }
        }

        stage('Run Monitoring Script') {
            steps {
                bat """
                python fim_daemon.py
                """
            }
        }
    }
}
