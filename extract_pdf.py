import PyPDF2
import sys

try:
    with open('/Users/kpatatas/Developer/WebDev/CVBuilder/CV_EUR_EN.pdf', 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ''
        for page in reader.pages:
            text += page.extract_text()
        print(text)
except ImportError:
    print('PyPDF2 not installed. Installing...')
    import subprocess
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'PyPDF2'])
    # Re-run after installation
    with open('/Users/kpatatas/Developer/WebDev/CVBuilder/CV_EUR_EN.pdf', 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ''
        for page in reader.pages:
            text += page.extract_text()
        print(text)
except Exception as e:
    print(f'Error: {e}')