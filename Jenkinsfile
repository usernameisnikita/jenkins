pipeline {
    agent any

    stages {
        stage('Clone Repo') {
            steps {
                git branch: 'main', url: 'https://github.com/usernameisnikita/jenkins'
            }
        }

        stage('Install Python Check') {
            steps {
                bat 'python --version'
            }
        }

        stage('Create Baseline') {
            steps {
                // ensure baseline exists before the one-time run
                bat 'python baseline.py'
            }
        }

        stage('One-time FIM scan (Jenkins)') {
            steps {
                // run fim_daemon.py once and exit so Jenkins job completes
                bat 'python fim_daemon.py --once'
            }
        }
    }

    post {
        success {
            echo 'Build completed successfully.'
        }
        failure {
            echo 'Build failed.'
        }
    }
}
