import json
import click
from .models import AppMetadata
from .engine import RiskEngine

@click.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output', '-o', default=None, help='Output file for the report')
def analyze(input_file, output):
    """
    Analyze a mobile app for fraud signals.
    
    INPUT_FILE: JSON file containing AppMetadata
    """
    try:
        with open(input_file, 'r') as f:
            data = json.load(f)
            
        app = AppMetadata(**data)
        engine = RiskEngine()
        result = engine.analyze(app)
        
        report = result.model_dump_json(indent=2)
        
        if output:
            with open(output, 'w') as f:
                f.write(report)
            click.echo(f"Report saved to {output}")
        else:
            click.echo(report)
            
    except Exception as e:
        click.echo(f"Error: {str(e)}", err=True)

if __name__ == '__main__':
    analyze()
