import re
text = """
- **Nº de Apólices Ativas:** 4.2 Milhões
- **Idade Média:** 45 anos
- **Capital Seguro Médio:** 5.000 € (Baixo, serve principalmente como auxílio funeral ou pequenas despesas pós-óbito).
- **Prémios Anuais Brutos:** 150 Milhões
"""
def test(pattern):
    match = re.search(pattern, text, re.IGNORECASE)
    if match:
        print(f"Match for {pattern}: {match.group(1)}")
    else:
        print(f"NO MATCH for {pattern}")

test(r'Apólices Ativas:\s*\*\*\s*([\d,.]+)')
test(r'Idade Média:\s*\*\*\s*([\d,.]+)')
test(r'Capital Seguro Médio:\s*\*\*\s*([\d,.]+)')
test(r'Prémios Anuais Brutos:\s*\*\*\s*([\d,.]+)')
