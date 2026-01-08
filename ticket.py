import sys

# 再帰の上限設定
sys.setrecursionlimit(10000)

def solve():
    adj = {}
    
    # --- 入力の読み込み ---
    lines = sys.stdin.readlines()
    
    for line in lines:
        if not line.strip():
            continue
            
        parts = line.strip().split(',')
        if len(parts) < 3:
            continue
            
        u = int(parts[0])
        v = int(parts[1])
        w = float(parts[2])
        
        # 有向グラフとして登録 (u -> v)
        adj.setdefault(u, []).append((v, w))

    max_distance = -1.0
    best_path = []

    def dfs(current_node, current_dist, path, visited):
        nonlocal max_distance, best_path

        # 最長記録の更新
        if current_dist > max_distance:
            max_distance = current_dist
            best_path = list(path)

        # 次の移動先の探索
        if current_node in adj:
            for neighbor, weight in adj[current_node]:
                
                # いかなる理由があっても、訪問済みの点には進まない
                if neighbor not in visited:
                    visited.add(neighbor)
                    path.append(neighbor)
                    
                    dfs(neighbor, current_dist + weight, path, visited)
                    
                    # バックトラック
                    path.pop()
                    visited.remove(neighbor)

    # --- 全ノードを始点として探索 ---
    all_nodes = sorted(adj.keys())
    for start_node in all_nodes:
        # 始点、距離0、パス[始点]、訪問済み{始点} でスタート
        dfs(start_node, 0.0, [start_node], {start_node})

    # --- 出力 ---
    for node_id in best_path:
        print(node_id)

if __name__ == '__main__':
    solve()