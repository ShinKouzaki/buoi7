import math

def tao_do_thi_euler_mau():
    """Tạo một đồ thị đơn giản có chu trình Euler."""
    graph_euler = {
        0: [1],
        1: [0,2],
        2: [1]
    }
    print("Đồ thị mẫu (danh sách kề):")
    for node, neighbors in graph_euler.items():
        print(f"Đỉnh {node}: {neighbors}")
    return graph_euler

def tinh_bac_cac_dinh(graph):
    """Tính bậc của mỗi đỉnh trong đồ thị."""
    bac_dinh = {}
    for node in graph:
        bac_dinh[node] = len(graph[node])
    return bac_dinh

def kiem_tra_lien_thong(graph):
    """Kiểm tra xem đồ thị có liên thông không."""
    if not graph: return True

    start_node = next(iter(graph))
    visited = set()
    stack = [start_node]

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                stack.append(neighbor)

    return len(visited) == len(graph) # Đúng nếu tất cả đỉnh được thăm

def kiem_tra_do_thi_euler(graph):
    """Kiểm tra điều kiện để có chu trình Euler."""
    if not kiem_tra_lien_thong(graph):
        print("Đồ thị KHÔNG LIÊN THÔNG.")
        return False

    bac_dinh = tinh_bac_cac_dinh(graph)
    print("Bậc của các đỉnh:")
    for node, bac in bac_dinh.items():
        print(f"Đỉnh {node}: Bậc {bac}")
        if bac % 2 != 0:
            print("=> Đồ thị KHÔNG phải đồ thị Euler (có đỉnh bậc lẻ).")
            return False
    print("=> Đồ thị LIÊN THÔNG và tất cả đỉnh đều bậc chẵn.")
    return True

# --- Chạy thử kiểm tra điều kiện ---
my_graph = tao_do_thi_euler_mau()
if kiem_tra_do_thi_euler(my_graph):
    print("Đồ thị này có thể có chu trình Euler.")
else:
    print("Đồ thị này không có chu trình Euler.")
