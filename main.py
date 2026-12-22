# grader entrypoint
import os

TEXT = "At 3:14 a.m. sitting on your alarm clock's glass face I drill your knuckle."

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    content = "".join([TEXT, "\n"])
    if not (1 <= len(content) <= 100 and content.strip()):
        raise ValueError('content validation failed')
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, 'entry.txt')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass
    print(path)
    print(len(content))

if __name__ == '__main__':
    main()
