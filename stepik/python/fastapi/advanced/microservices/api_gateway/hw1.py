def select_service(path, posts_url, categories_url):
    if path.startswith("posts"):
        return posts_url
    if path.startswith("categories"):
        return categories_url
    return None
