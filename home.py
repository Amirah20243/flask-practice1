from flask import Flask

app = Flask(__name__)

@app.route('/')
def bio():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Amirah.tata - Biography</title>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f5f7fa;
                color: #333;
                padding: 30px;
                max-width: 800px;
                margin: auto;
            }
            h1 {
                text-align: center;
                color: #2c3e50;
                margin-bottom: 20px;
            }
            .profile-pic {
                display: block;
                margin: 0 auto 20px;
                width: 180px;
                height: 180px;
                border-radius: 50%;
                object-fit: cover;
                border: 4px solid #ecf0f1;
                box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            }
            .bio-section {
                line-height: 1.7;
                text-align: justify;
            }
            .bio-section p {
                margin-bottom: 15px;
            }
        </style>
    </head>
    <body>
        <h1>About Amirah.tata</h1>
        <img src="/static/profile.jpg" alt="Amirah.tata" class="profile-pic">
        <div class="bio-section">
            <p>Hello! I'm <strong>Amirah.tata</strong>, a passionate learner and developer exploring web technologies like Flask, HTML, CSS, and JavaScript.</p>
            <p>I enjoy building simple yet functional web applications and am currently deepening my understanding of Python-based frameworks.</p>
            <p>When I'm not coding, I love learning new tools, solving problems, and sharing knowledge with others.</p>
        </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)