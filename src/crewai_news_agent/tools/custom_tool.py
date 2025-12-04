from dotenv import load_dotenv
from crewai_tools import SerperDevTool
import os

load_dotenv()

# Set the SERPER_API_KEY environment variable
os.environ['SERPER_API_KEY'] = os.getenv('SERPER_API_KEY')

# Create the SerperDevTool instance
tool = SerperDevTool()
