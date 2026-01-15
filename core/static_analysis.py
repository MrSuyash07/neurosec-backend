def extract_suspicious_strings(file_path):
    keywords = ["powershell", "cmd.exe", "eval", "http", "wget", "curl"]
    found = []

    try:
        with open(file_path, errors="ignore") as f:
            content = f.read().lower()
            for k in keywords:
                if k in content:
                    found.append(k)
    except:
        pass

    return found
