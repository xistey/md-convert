import argparse
import re

def md_to_html(md):
    md = re.sub(r'^### (.+)$', r'<h3>\1</h3>', md, flags=re.M)
    md = re.sub(r'^## (.+)$', r'<h2>\1</h2>', md, flags=re.M)
    md = re.sub(r'^# (.+)$', r'<h1>\1</h1>', md, flags=re.M)
    md = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', md)
    md = re.sub(r'\*(.+?)\*', r'<em>\1</em>', md)
    md = re.sub(r'`(.+?)`', r'<code>\1</code>', md)
    md = re.sub(r'^- (.+)$', r'<li>\1</li>', md, flags=re.M)
    md = re.sub(r'(<li>.*</li>)', r'<ul>\1</ul>', md, flags=re.S)
    lines = []
    for line in md.split('\n'):
        if line.strip() and not line.startswith('<'):
            lines.append(f'<p>{line}</p>')
        else: lines.append(line)
    return '<html><body>' + '\n'.join(lines) + '</body></html>'

def main():
    parser = argparse.ArgumentParser(description='Convert MD to HTML')
    parser.add_argument('input', help='Input .md file')
    parser.add_argument('-o', '--output', help='Output .html file')
    args = parser.parse_args()
    with open(args.input) as f: md = f.read()
    html = md_to_html(md)
    out = args.output or args.input.replace('.md', '.html')
    with open(out, 'w') as f: f.write(html)
    print(f"Converted: {out}")

if __name__ == '__main__': main()