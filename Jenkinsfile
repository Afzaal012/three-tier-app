
pipeline {
    agent any

    stages {
        stage('Build Application') {
            steps {
                echo 'Preparing Selenium Environment'
                sh 'python3 --version'
                sh 'google-chrome --version'
            }
        }

        stage('Test Application') {
            steps {
                echo 'Running Selenium Test'
                sh 'python3 -m pip install selenium --break-system-packages'
                sh 'python3 firsttest.py'
            }
        }
    }

    post {
        success {
            echo 'Selenium Test Completed Successfully!'
        }
        failure {
            echo 'Selenium Test Failed!'
        }
    }
}

