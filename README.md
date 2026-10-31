# auction-marketplace-django
Django-based marketplace for direct sales and online auctions

## Development setup

Use CPython 3.14.10. Django 6.1.2 supports the Python 3.14 series. Pillow is included for product image handling.

On Windows, create and activate a virtual environment, then install the pinned dependencies:

```powershell
py -3.14 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

In Git Bash, activate the same environment with:

```bash
source venv/Scripts/activate
```
