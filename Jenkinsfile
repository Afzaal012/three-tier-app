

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
                sh 'python3 selenium_test.py'
            }
        }

        stage('Deploy Application') {
            steps {
                echo 'Selenium tests passed. Application is ready for deployment.'
            }
        }
    }

    post {
        success {
            echo 'Build, Selenium Test and Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}


