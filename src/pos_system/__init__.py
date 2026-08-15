import click
import sys
from pathlib import Path

project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from database.schema import Scheme
from database.seed import Seed

@click.group()
def pos_system():
    pass

@pos_system.command()
def start():
    """Initialize database and start POS system"""
    try:
        schema = Scheme()
        schema.create_scheme()
        
        seed = Seed()
        seed.seed_data()
    except Exception as e:
        print(f"❌ Error: {e}")
        
def main():
    pos_system()