from flask import Flask, render_template, session, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'dev'

MODULES_DATA = {
    1: {
        'title': 'Intro to Block Coding',
        'icon': '📘',
        'description': 'Understand blocks, events, and sequencing.',
        'lessons': [
            {
                'id': 1,
                'title': 'What is Block Coding?',
                'content': 'Block coding is a visual programming method where you drag and drop blocks instead of writing text code. It\'s perfect for beginners!',
                'example': 'Think of it like building with LEGO blocks - each block represents a command.',
                'exercise': 'Try arranging blocks in sequence: Start → Move Forward → Turn Right → Stop'
            },
            {
                'id': 2,
                'title': 'Events and Triggers',
                'content': 'Events are things that happen in your program. A trigger starts an action when an event occurs.',
                'example': 'When button clicked → Play sound → Show message',
                'exercise': 'Create a sequence: When [Space] pressed → Change color → Wait 2 seconds'
            },
            {
                'id': 3,
                'title': 'Loops and Repetition',
                'content': 'Loops let you repeat actions multiple times without copying the same blocks over and over.',
                'example': 'Repeat 5 times: Move forward → Turn right',
                'exercise': 'Use a loop to draw a square shape'
            },
            {
                'id': 4,
                'title': 'Mini Project: Animated Story',
                'content': 'Create a simple animated story using all the concepts you learned!',
                'example': 'Combine events, sequences, and loops to make characters move and interact.',
                'exercise': 'Build a story with at least 3 characters and 5 different actions'
            }
        ]
    },
    2: {
        'title': 'SDG Project Ideas',
        'icon': '💡',
        'description': 'Choose a social problem and design a solution using code.',
        'lessons': [
            {
                'id': 1,
                'title': 'Understanding SDGs',
                'content': 'The Sustainable Development Goals are 17 global goals to create a better world by 2030.',
                'example': 'SDG 6: Clean Water, SDG 13: Climate Action, SDG 4: Quality Education',
                'exercise': 'Pick one SDG that interests you and explain why it\'s important'
            },
            {
                'id': 2,
                'title': 'Problem Identification',
                'content': 'Learn to identify problems in your community that technology can help solve.',
                'example': 'Problem: Waste sorting is confusing → Solution: App that identifies recyclables',
                'exercise': 'Write down 3 problems in your community and brainstorm tech solutions'
            },
            {
                'id': 3,
                'title': 'Designing Your Solution',
                'content': 'Break down your solution into steps and features that you can build with code.',
                'example': 'Water quality monitor: 1) Sensor reads data 2) App shows results 3) Alerts if unsafe',
                'exercise': 'Create a flowchart for your project idea'
            },
            {
                'id': 4,
                'title': 'Mini Project: SDG Prototype',
                'content': 'Build a simple prototype of your SDG-aligned project!',
                'example': 'Use block coding to simulate your solution',
                'exercise': 'Create a working prototype with at least 3 interactive features'
            }
        ]
    },
    3: {
        'title': 'Data & Sensors',
        'icon': '📊',
        'description': 'Basics of using data for environmental monitoring.',
        'lessons': [
            {
                'id': 1,
                'title': 'What are Sensors?',
                'content': 'Sensors are devices that detect and measure physical properties like temperature, light, or motion.',
                'example': 'Temperature sensor, Light sensor, Motion detector',
                'exercise': 'Name 5 sensors you use in everyday life (hint: your phone has many!)'
            },
            {
                'id': 2,
                'title': 'Collecting Data',
                'content': 'Learn how sensors collect data and how we can use that information to make decisions.',
                'example': 'Temperature sensor → Records data every hour → Creates a graph showing changes',
                'exercise': 'Design a data collection plan for monitoring classroom temperature'
            },
            {
                'id': 3,
                'title': 'Visualizing Data',
                'content': 'Turn raw numbers into charts and graphs that are easy to understand.',
                'example': 'Bar chart showing pollution levels, Line graph showing temperature over time',
                'exercise': 'Create a simple chart showing data you collected'
            },
            {
                'id': 4,
                'title': 'Mini Project: Environmental Monitor',
                'content': 'Build a simulation of an environmental monitoring system!',
                'example': 'Track air quality, temperature, and humidity in your area',
                'exercise': 'Create a dashboard that displays sensor data and sends alerts'
            }
        ]
    }
}

PROJECTS_DATA = [
    {
        'id': 1,
        'title': 'Clean Water Alert System',
        'sdg': 'SDG 6: Clean Water',
        'author': 'Maria Santos',
        'date': 'Nov 15, 2024',
        'description': 'A sensor-based system that monitors water quality in real-time and sends alerts when contamination is detected. Uses pH sensors, turbidity sensors, and a simple notification system.',
        'tools': ['Block Coding', 'Water Sensors', 'Alert System'],
        'impact': 'Can help communities identify water contamination early and prevent waterborne diseases.',
        'image': 'water-project.jpg'
    },
    {
        'id': 2,
        'title': 'Smart Recycling Bin',
        'sdg': 'SDG 12: Responsible Consumption',
        'author': 'Juan Dela Cruz',
        'date': 'Nov 20, 2024',
        'description': 'An intelligent waste sorting system that uses sensors to identify different types of waste and guides users to the correct bin. Includes visual indicators and gamification elements.',
        'tools': ['Block Coding', 'Proximity Sensors', 'LED Indicators'],
        'impact': 'Increases recycling rates by making waste sorting easier and more engaging.',
        'image': 'recycle-project.jpg'
    },
    {
        'id': 3,
        'title': 'Air Quality Monitor',
        'sdg': 'SDG 13: Climate Action',
        'author': 'Ana Reyes',
        'date': 'Nov 25, 2024',
        'description': 'A portable device that measures air quality in different locations and creates a map of pollution levels in the community. Data is displayed through a simple dashboard.',
        'tools': ['Block Coding', 'Air Quality Sensors', 'Data Visualization'],
        'impact': 'Helps communities identify pollution hotspots and advocate for cleaner air.',
        'image': 'air-project.jpg'
    },
    {
        'id': 4,
        'title': 'Garden Watering System',
        'sdg': 'SDG 2: Zero Hunger',
        'author': 'Pedro Garcia',
        'date': 'Dec 1, 2024',
        'description': 'An automated watering system that monitors soil moisture and waters plants only when needed. Helps conserve water while ensuring healthy plant growth.',
        'tools': ['Block Coding', 'Soil Moisture Sensor', 'Water Pump'],
        'impact': 'Promotes sustainable urban gardening and food security.',
        'image': 'garden-project.jpg'
    },
    {
        'id': 5,
        'title': 'Energy Usage Tracker',
        'sdg': 'SDG 7: Affordable Clean Energy',
        'author': 'Sofia Martinez',
        'date': 'Dec 5, 2024',
        'description': 'A home energy monitoring system that tracks electricity usage in real-time and provides suggestions for reducing consumption. Includes monthly reports and savings calculations.',
        'tools': ['Block Coding', 'Current Sensors', 'Dashboard'],
        'impact': 'Helps families reduce energy bills and carbon footprint.',
        'image': 'energy-project.jpg'
    },
    {
        'id': 6,
        'title': 'Learning Buddy App',
        'sdg': 'SDG 4: Quality Education',
        'author': 'Carlos Ramos',
        'date': 'Dec 10, 2024',
        'description': 'An interactive educational app that uses gamification to make learning math and science fun. Features quizzes, challenges, and progress tracking.',
        'tools': ['Block Coding', 'Interactive UI', 'Gamification'],
        'impact': 'Makes education more engaging and accessible for students.',
        'image': 'learning-project.jpg'
    }
]

RESOURCES_DATA = {
    'tutorials': [
        {
            'id': 1,
            'title': 'Getting Started with Block Coding',
            'category': 'Tutorial',
            'duration': '15 min read',
            'description': 'Learn the basics of block-based programming and create your first interactive program.',
            'link': '/resource/1'
        },
        {
            'id': 2,
            'title': 'Understanding the 17 SDGs',
            'category': 'Guide',
            'duration': '20 min read',
            'description': 'A comprehensive guide to the Sustainable Development Goals and how technology can address them.',
            'link': '/resource/2'
        },
        {
            'id': 3,
            'title': 'Working with Sensors and Data',
            'category': 'Tutorial',
            'duration': '25 min read',
            'description': 'Learn how to connect sensors, collect data, and visualize information for environmental monitoring.',
            'link': '/resource/3'
        }
    ],
    'case_studies': [
        {
            'id': 4,
            'title': 'Tech for Clean Water in Rural Communities',
            'category': 'Case Study',
            'duration': '12 min read',
            'description': 'How a group of students created a low-cost water quality monitoring system for their community.',
            'link': '/resource/4'
        },
        {
            'id': 5,
            'title': 'Building a Smart City with Student Projects',
            'category': 'Case Study',
            'duration': '18 min read',
            'description': 'Success stories of student-led projects that improved urban living through technology.',
            'link': '/resource/5'
        },
        {
            'id': 6,
            'title': 'From Classroom to Community Impact',
            'category': 'Case Study',
            'duration': '15 min read',
            'description': 'Real-world examples of how coding projects created lasting change in local communities.',
            'link': '/resource/6'
        }
    ],
    'tools': [
        {
            'id': 7,
            'title': 'Best Block Coding Platforms for Beginners',
            'category': 'Tools & Resources',
            'duration': '10 min read',
            'description': 'A curated list of the best platforms to start your block coding journey.',
            'link': '/resource/7'
        },
        {
            'id': 8,
            'title': 'Free Sensors and Hardware for Students',
            'category': 'Tools & Resources',
            'duration': '8 min read',
            'description': 'Affordable and free resources for building your SDG-aligned tech projects.',
            'link': '/resource/8'
        },
        {
            'id': 9,
            'title': 'Project Planning Template',
            'category': 'Tools & Resources',
            'duration': '5 min read',
            'description': 'Download our free template to plan and organize your SDG technology project.',
            'link': '/resource/9'
        }
    ]
}

@app.route('/')
def index():
    return render_template('index.html', current_year=datetime.now().year)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/modules')
def modules():
    modules_list = []
    for module_id, module_data in MODULES_DATA.items():
        modules_list.append({
            'id': module_id,
            'title': module_data['title'],
            'icon': module_data['icon'],
            'description': module_data['description']
        })
    return render_template('modules.html', modules=modules_list)

@app.route('/module/<int:module_id>')
def module_view(module_id):
    if module_id not in MODULES_DATA:
        return redirect(url_for('modules'))
    
    module = MODULES_DATA[module_id]
    return render_template('module_view.html', module=module, module_id=module_id)

@app.route('/module/<int:module_id>/lesson/<int:lesson_id>', methods=['GET', 'POST'])
def lesson_view(module_id, lesson_id):
    if module_id not in MODULES_DATA:
        return redirect(url_for('modules'))
    
    module = MODULES_DATA[module_id]
    if lesson_id < 1 or lesson_id > len(module['lessons']):
        return redirect(url_for('module_view', module_id=module_id))
    
    if request.method == 'POST':
        answer = request.form.get('answer')
        flash('Your answer has been saved!', 'success')
        return redirect(url_for('lesson_view', module_id=module_id, lesson_id=lesson_id))
    
    lesson = module['lessons'][lesson_id - 1]
    total_lessons = len(module['lessons'])
    progress = int((lesson_id / total_lessons) * 100)
    
    return render_template('lesson_view.html', 
                         module=module, 
                         module_id=module_id,
                         lesson=lesson,
                         lesson_id=lesson_id,
                         total_lessons=total_lessons,
                         progress=progress)

@app.route('/projects')
def projects():
    return render_template('projects.html', projects=PROJECTS_DATA)

@app.route('/project/<int:project_id>')
def project_detail(project_id):
    project = next((p for p in PROJECTS_DATA if p['id'] == project_id), None)
    if not project:
        return redirect(url_for('projects'))
    return render_template('project_detail.html', project=project)

@app.route('/resources')
def resources():
    return render_template('resources.html', resources=RESOURCES_DATA)

@app.route('/resource/<int:resource_id>')
def resource_detail(resource_id):
    all_resources = (RESOURCES_DATA['tutorials'] + 
                    RESOURCES_DATA['case_studies'] + 
                    RESOURCES_DATA['tools'])
    resource = next((r for r in all_resources if r['id'] == resource_id), None)
    if not resource:
        return redirect(url_for('resources'))
    return render_template('resource_detail.html', resource=resource)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()

        if not email:
            flash('Email is required.', 'danger')
            return redirect(url_for('login'))

        if '@' not in email or '.' not in email:
            flash('Please enter a valid email address.', 'danger')
            return redirect(url_for('login'))

        if not password:
            flash('Password is required.', 'danger')
            return redirect(url_for('login'))

        session['user'] = {'name': 'Student', 'email': email}
        flash('Successfully logged in!', 'success')
        return redirect(url_for('dashboard'))

    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()

        if not name:
            flash('Name is required.', 'danger')
            return redirect(url_for('register'))

        if not email:
            flash('Email is required.', 'danger')
            return redirect(url_for('register'))

        if '@' not in email or '.' not in email:
            flash('Please enter a valid email address.', 'danger')
            return redirect(url_for('register'))

        if not password:
            flash('Password is required.', 'danger')
            return redirect(url_for('register'))

        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return redirect(url_for('register'))

        session['user'] = {'name': name, 'email': email}
        flash('Account created successfully!', 'success')
        return redirect(url_for('dashboard'))

    return render_template('register.html')


@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        session['user'] = {'name': 'Student'}
    modules = {}
    for i in range(1, 4):
        if i in MODULES_DATA:
            modules[i] = MODULES_DATA[i]
    projects = PROJECTS_DATA[:2]
    return render_template('dashboard.html', 
                         modules=modules,
                         projects=projects)

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/admin')
def admin():
    return render_template('admin_dashboard.html')

if __name__ == '__main__':
    app.run(debug=True)