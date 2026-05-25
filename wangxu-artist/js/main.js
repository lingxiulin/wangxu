/**
 * ============================================
 * 王旭工笔画网站 — 交互脚本（工笔画视觉风格）
 * ============================================
 */

(function () {
    'use strict';

    /* ---------- 移动端导航切换 ---------- */
    const navToggle = document.getElementById('navToggle');
    const navLinks  = document.getElementById('navLinks');

    if (navToggle && navLinks) {
        navToggle.addEventListener('click', function () {
            navToggle.classList.toggle('open');
            navLinks.classList.toggle('open');
        });
        navLinks.querySelectorAll('.nav-link').forEach(function (link) {
            link.addEventListener('click', function () {
                navToggle.classList.remove('open');
                navLinks.classList.remove('open');
            });
        });
    }

    /* ---------- 导航栏滚动效果 ---------- */
    const mainNav = document.getElementById('mainNav');

    function handleNavScroll() {
        if (!mainNav) return;
        if (window.scrollY > 60) {
            mainNav.classList.add('scrolled');
        } else {
            mainNav.classList.remove('scrolled');
        }
    }

    if (mainNav) {
        window.addEventListener('scroll', handleNavScroll, { passive: true });
        handleNavScroll();
    }

    /* ---------- 滚动淡入（如画卷缓缓展开）---------- */
    const fadeElements = document.querySelectorAll('.fade-in');

    function checkFadeIn() {
        const triggerBottom = window.innerHeight * 0.88;
        fadeElements.forEach(function (el) {
            const box = el.getBoundingClientRect();
            if (box.top < triggerBottom) {
                el.classList.add('visible');
            }
        });
    }

    if (fadeElements.length > 0) {
        window.addEventListener('scroll', checkFadeIn, { passive: true });
        // 页面加载后延迟一帧执行，确保布局完毕
        requestAnimationFrame(checkFadeIn);
    }

    /* ---------- 平滑滚动到锚点 ---------- */
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            const target = document.querySelector(targetId);
            if (target) {
                e.preventDefault();
                const navHeight = mainNav ? mainNav.offsetHeight : 0;
                const targetTop = target.getBoundingClientRect().top + window.scrollY - navHeight - 16;
                window.scrollTo({ top: targetTop, behavior: 'smooth' });
            }
        });
    });

    /* ---------- 图片降级处理 ---------- */
    document.querySelectorAll('img').forEach(function (img) {
        img.addEventListener('error', function () {
            // 若图片本身有 onerror 属性则跳过
            if (img.getAttribute('onerror')) return;
            this.style.display = 'none';
            const parent = this.parentElement;
            if (parent) {
                parent.style.backgroundColor = '#F5EDDF';
                parent.style.display = 'flex';
                parent.style.alignItems = 'center';
                parent.style.justifyContent = 'center';
                const ph = document.createElement('div');
                ph.style.cssText = 'color:#A67B5B;font-family:"华文楷书","KaiTi",serif;font-size:0.85rem;letter-spacing:0.2em;opacity:0.6;writing-mode:vertical-rl;';
                ph.textContent = '画稿待收';
                parent.appendChild(ph);
            }
        });
    });

    /* ---------- 印章交互提示 ---------- */
    const sealFixed = document.querySelector('.seal-fixed');
    if (sealFixed) {
        sealFixed.setAttribute('title', '');
    }

})();
