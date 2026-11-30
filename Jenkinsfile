pipeline {
    agent none
    parameters {
        gitParameter (
            defaultValue: '0.0.0',
            description: 'Tagged version of an application to build',
            type: 'PT_TAG',
            selectedValue: 'DEFAULT',
            name: 'GIT_TAG',
            sortMode: 'DESCENDING_SMART'
        )
    }

    options {
        timeout(time: 10, unit: 'MINUTES')
        timestamps()
    }

    stages {
        stage('checkout'){
            agent any
            steps{
                checkout scmGit(
                    branches: [[name: "refs/tags/${params.GIT_TAG}"]],
                    extensions: [cleanBeforeCheckout()],
                    userRemoteConfigs: [[
                        url: 'https://github.com/khripkooleg/python-jenkins-pipeline',
                        credentialsId: 'github-creds',
                        name: 'origin'
                    ]]
                )
            }
        }
        stage('Unit Test') { 
            agent any
            steps {
                sh '''
                    docker build -f Dockerfile.test -t python-app:test .
                    docker run --rm -v "${WORKSPACE}:/app" python-app:test
                '''    
            }
        }
        stage('SonarQube'){
            steps {
                withSonarQubeEnv('SonarQube'){
                    sh '''
                        docker run --rm \
                          --network automation_network \
                          -e SONAR_HOST_URL="${SONAR_HOST_URL}" \
                          -e SONAR_TOKEN="${SONAR_AUTH_TOKEN}" \
                          -v "${WORKSPACE}:/usr/src" \
                          sonarsource/sonar-scanner-cli
                    '''
                }
            }
        }
    }
}