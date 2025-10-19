       document.addEventListener('DOMContentLoaded', function() {
            document.querySelectorAll('.menu-section').forEach(section => {
                const sectionId = section.getAttribute('data-section');
                const btn = section.querySelector('.collapse-btn');
                const submenu = section.querySelector('.submenu');
                
                const savedState = localStorage.getItem(`menu_${sectionId}_expanded`);
                
                if (savedState === 'true') {
                    btn.classList.remove('collapsed');
                    submenu.classList.add('expanded');
                }
                

                btn.addEventListener('click', function() {
                    const isCollapsed = this.classList.toggle('collapsed');
                    submenu.classList.toggle('expanded');
                    

                localStorage.setItem(`menu_${sectionId}_expanded`, !isCollapsed);
                });
            });
        });


