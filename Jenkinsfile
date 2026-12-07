
pipeline {
    agent any

    stages {
        stage('Build Application') {
            steps {
                echo 'Preparing Selenium Environment'
                sh 'python3 --version'
                sh 'google-chrome --version'
                sh 'docker --version'
                sh 'docker compose version'
            }
        }

        stage('Start Application') {
            steps {
                sh '''
                    export DB_PASSWORD=lab-db-password-change-me
                    export MYSQL_ROOT_PASSWORD=lab-root-password-change-me
                    export FRONTEND_PORT=18081

                    docker compose -p selenium-test up -d --build
                '''
            }
        }

        stage('Test Application') {
            steps {
                sh '''
                    set -e

                    for i in $(seq 1 45); do
                        if curl -fsS http://127.0.0.1:18081/api/health; then
                            break
                        fi
                        sleep 2
                    done

                    python3 selenium_test.py
                '''
            }
        }
    }

    post {
        always {
            sh '''
                export DB_PASSWORD=lab-db-password-change-me
                export MYSQL_ROOT_PASSWORD=lab-root-password-change-me
                export FRONTEND_PORT=18081

                docker compose -p selenium-test down --volumes --remove-orphans || true
            '''
        }

        success {
            echo 'Selenium testing completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}



