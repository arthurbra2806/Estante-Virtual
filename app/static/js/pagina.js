// Validação do formulário
function validarForm() {
    const tipo = document.getElementById('tipo').value;
    const titulo = document.querySelector('input[name="titulo"]').value;
    const ano = document.querySelector('input[name="ano"]').value;
    const extra = document.getElementById('extra').value;
    
    if (!tipo) {
        alert('Por favor, selecione um tipo de item');
        return false;
    }
    
    if (!titulo.trim()) {
        alert('Por favor, insira um título');
        return false;
    }
    
    if (parseInt(ano) < 1900 || parseInt(ano) > 2024) {
        alert('Por favor, insira um ano válido (1900-2024)');
        return false;
    }
    
    if (!extra.trim()) {
        alert('Por favor, preencha o campo de detalhe');
        return false;
    }
    
    return true;
}

// Atualizar label do campo extra baseado no tipo
document.addEventListener('DOMContentLoaded', function() {
    const tipoSelect = document.getElementById('tipo');
    const extraLabel = document.getElementById('extra-label');
    const extraInput = document.getElementById('extra');
    
    tipoSelect.addEventListener('change', function() {
        const tipo = this.value;
        if (tipo === 'livro') {
            extraLabel.textContent = 'Autor:';
            extraInput.placeholder = 'Nome do autor';
        } else if (tipo === 'filme') {
            extraLabel.textContent = 'Diretor:';
            extraInput.placeholder = 'Nome do diretor';
        } else if (tipo === 'revista') {
            extraLabel.textContent = 'Edição:';
            extraInput.placeholder = 'Número da edição';
        } else {
            extraLabel.textContent = 'Detalhe:';
            extraInput.placeholder = 'Autor, Diretor ou Edição';
        }
    });
    
    // Confirmar remoção
    const removeLinks = document.querySelectorAll('.btn-remove');
    removeLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            if (!confirm('Tem certeza que deseja remover este item?')) {
                e.preventDefault();
            }
        });
    });
});