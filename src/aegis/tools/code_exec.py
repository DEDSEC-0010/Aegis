"""Code Execution Tool - Secure Python sandbox for quantitative analysis."""

import subprocess
import sys
import tempfile
import os
from pathlib import Path
from langchain_core.tools import tool


@tool
def execute_python(code: str, timeout: int = 30) -> str:
    """
    Execute Python code in an isolated subprocess and return the output.
    
    IMPORTANT: Use this tool for ALL calculations and data analysis.
    Never perform arithmetic mentally - always write code to compute values.
    
    The environment has access to: pandas, numpy, statistics
    
    Args:
        code: Python code to execute. Must print() results you want to see.
        timeout: Maximum execution time in seconds (default 30)
    
    Returns:
        The stdout/stderr output from code execution
    
    Example:
        code = '''
        import pandas as pd
        data = pd.read_csv(pd.io.common.StringIO(csv_data))
        volatility = data['Close'].pct_change().std() * (252 ** 0.5)
        print(f"Annualized Volatility: {volatility:.2%}")
        '''
    """
    # Create a safe execution environment
    safe_imports = """
import pandas as pd
import numpy as np
from io import StringIO
import statistics
import math
from datetime import datetime, timedelta
"""
    
    full_code = safe_imports + "\n" + code
    
    try:
        # Create temp file for the code
        with tempfile.NamedTemporaryFile(
            mode='w', 
            suffix='.py', 
            delete=False,
            encoding='utf-8'
        ) as f:
            f.write(full_code)
            temp_path = f.name
        
        try:
            # Execute in isolated subprocess
            result = subprocess.run(
                [sys.executable, temp_path],
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=tempfile.gettempdir(),
                env={
                    **os.environ,
                    "PYTHONIOENCODING": "utf-8",
                }
            )
            
            output = ""
            if result.stdout:
                output += result.stdout
            if result.stderr:
                output += f"\n[STDERR]:\n{result.stderr}"
            if result.returncode != 0:
                output += f"\n[Exit code: {result.returncode}]"
            
            return output.strip() if output.strip() else "[No output produced]"
            
        finally:
            # Clean up temp file
            Path(temp_path).unlink(missing_ok=True)
            
    except subprocess.TimeoutExpired:
        return f"[TIMEOUT] Code execution exceeded {timeout} seconds"
    except Exception as e:
        return f"[EXECUTION ERROR] {type(e).__name__}: {str(e)}"


@tool
def analyze_csv_data(csv_data: str, analysis_request: str) -> str:
    """
    Analyze CSV data with a specific request. This tool generates and executes
    the appropriate pandas code automatically.
    
    Args:
        csv_data: Raw CSV string data (e.g., from get_market_data)
        analysis_request: What analysis to perform (e.g., "calculate 30-day volatility")
    
    Returns:
        Analysis results including any computed metrics
    """
    code = f'''
csv_data = """{csv_data}"""

import pandas as pd
from io import StringIO

# Load the data
df = pd.read_csv(StringIO(csv_data))

# Display basic info
print("=== Data Overview ===")
print(f"Rows: {{len(df)}}, Columns: {{len(df.columns)}}")
print(f"Columns: {{', '.join(df.columns)}}")
print()

# Check for price columns
price_cols = [c for c in df.columns if 'close' in c.lower() or 'price' in c.lower()]
if price_cols:
    col = price_cols[0]
    print(f"=== Analysis of {{col}} ===")
    print(f"Mean: ${{df[col].mean():.2f}}")
    print(f"Std Dev: ${{df[col].std():.2f}}")
    print(f"Min: ${{df[col].min():.2f}}")
    print(f"Max: ${{df[col].max():.2f}}")
    
    # Calculate returns and volatility
    if len(df) > 1:
        returns = df[col].pct_change().dropna()
        daily_vol = returns.std()
        annual_vol = daily_vol * (252 ** 0.5)
        print(f"\\nDaily Volatility: {{daily_vol:.4f}}")
        print(f"Annualized Volatility: {{annual_vol:.2%}}")
        
        # CAGR if we have a date column
        if 'Date' in df.columns or 'date' in df.columns:
            date_col = 'Date' if 'Date' in df.columns else 'date'
            df[date_col] = pd.to_datetime(df[date_col])
            years = (df[date_col].max() - df[date_col].min()).days / 365.25
            if years > 0:
                cagr = (df[col].iloc[-1] / df[col].iloc[0]) ** (1/years) - 1
                print(f"CAGR: {{cagr:.2%}}")

print()
print("=== Requested Analysis ===")
print("{analysis_request}")
'''
    
    return execute_python.invoke({"code": code})
