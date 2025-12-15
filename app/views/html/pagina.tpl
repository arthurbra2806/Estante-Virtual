<!DOCTYPE html>
<html>
<head>
    <title>Estante Virtual</title>
    <link rel="stylesheet" href="/static/css/pagina.css">
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📚 Estante Virtual</h1>
            <div class="user-info">
                <span>Usuário: {{usuario}}</span>
                <a href="/logout" class="logout-btn">Sair</a>
            </div>
        </div>
        
        <div class="content">
            <div class="form-section">
                <h2>➕ Adicionar Novo Item</h2>
                <form method="POST" action="/adicionar" onsubmit="return validarForm()">
                    <div class="form-group">
                        <label>Tipo:</label>
                        <select name="tipo" id="tipo" required>
                            <option value="">Selecione...</option>
                            <option value="livro">📖 Livro</option>
                            <option value="filme">🎬 Filme</option>
                            <option value="revista">📰 Revista</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label>Título:</label>
                        <input type="text" name="titulo" required>
                    </div>
                    
                    <div class="form-group">
                        <label>Ano:</label>
                        <input type="number" name="ano" min="1900" max="2024" required>
                    </div>
                    
                    <div class="form-group">
                        <label id="extra-label">Detalhe:</label>
                        <input type="text" name="extra" id="extra" placeholder="Autor, Diretor ou Edição" required>
                    </div>
                    
                    <button type="submit" class="btn-add">Adicionar à Estante</button>
                </form>
            </div>
            
            <div class="items-section">
                <h2>Itens na Estante ({{total}})</h2>
                
                % if not itens:
                <p class="empty">Estante vazia. Adicione seu primeiro item!</p>
                % else:
                <div class="items-grid">
                    % for item in itens:
                    <div class="item-card {{item.tipo}}">
                        <div class="item-header">
                            % if item.tipo == 'livro':
                            <span class="icon">📖</span>
                            % elif item.tipo == 'filme':
                            <span class="icon">🎬</span>
                            % else:
                            <span class="icon">📰</span>
                            % end
                            <h3>{{item.titulo}}</h3>
                        </div>
                        
                        <div class="item-details">
                            <p><strong>Ano:</strong> {{item.ano}}</p>
                            <p><strong>Tipo:</strong> {{item.tipo}}</p>
                            % if hasattr(item, 'autor'):
                            <p><strong>Autor:</strong> {{item.autor}}</p>
                            % elif hasattr(item, 'diretor'):
                            <p><strong>Diretor:</strong> {{item.diretor}}</p>
                            % elif hasattr(item, 'edicao'):
                            <p><strong>Edição:</strong> {{item.edicao}}</p>
                            % end
                        </div>
                        
                        <div class="item-actions">
                            <a href="/remover/{{item.id}}" class="btn-remove" onclick="return confirm('Remover este item?')">
                                🗑️ Remover
                            </a>
                        </div>
                    </div>
                    % end
                </div>
                % end
            </div>
        </div>
    </div>
    
    <script src="/static/js/pagina.js"></script>
</body>
</html>