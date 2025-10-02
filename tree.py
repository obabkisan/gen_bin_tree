# определяем стандартные функции для левой ветви
def left_branch(root):
    return root * 3 + 1


# определяем стандартные функции для правой ветви
def right_branch(root):
    return 3 * root - 1


def gen_bin_tree(height, root, l_b=left_branch, r_b=right_branch):
    """
    Функция рекурсивно генерирует бинарное дерево заданной высоты и корня

    args:
        height: количество уровней дерева
        root: корень дерева
        l_b: расчет значения левой ветви
        r_b: расчет значения правой ветви

    returns:
        словарь, подставляющий бинарное дерево
        листовые узлы хранятся как словари вида {'значение': []}
    """
    if height <= 0:
        return {f'{root}': []}  # возвращаем пустой словарь, если достигли конца дерева
    else:
        # рассчитываем значения левой и правой ветвей
        left_val, right_val = l_b(root), r_b(root)

        # рекурсивно формируем дерево
        return {
            f'{root}': [  # корневой узел представляется ключом
                gen_bin_tree(height - 1, left_val, l_b=l_b, r_b=r_b),
                gen_bin_tree(height - 1, right_val, l_b=l_b, r_b=r_b)
            ]
        }


# запускаем функцию с нужными параметрами
tree = gen_bin_tree(height=5, root=10)
print(tree)
