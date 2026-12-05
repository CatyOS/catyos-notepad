pkgname=catyos-notepad
pkgver=0.1.0
pkgrel=1
pkgdesc="A lightweight desktop text editor for CatyOS Linux"
arch=('any')
url="https://github.com/CatyOS/catyos-notepad"
license=('MIT')
depends=('python' 'pyside6')

package() {

    # Application source
    install -d "$pkgdir/usr/lib/$pkgname"
    install -m 644 "$startdir"/src/*.py \
        "$pkgdir/usr/lib/$pkgname/"

    # Application launcher
    install -d "$pkgdir/usr/bin"

    cat > "$pkgdir/usr/bin/catyos-notepad" <<'EOF'
#!/bin/sh
exec /usr/bin/python /usr/lib/catyos-notepad/main.py "$@"
EOF

    chmod 755 "$pkgdir/usr/bin/catyos-notepad"

    # Desktop entry
    install -Dm 644 "$startdir/packaging/$pkgname.desktop" \
        "$pkgdir/usr/share/applications/$pkgname.desktop"

    # Application icon
    if [ -f "$startdir/assets/icons/catyos-notepad.png" ]; then
        install -Dm 644 "$startdir/assets/icons/catyos-notepad.png" \
            "$pkgdir/usr/share/icons/hicolor/256x256/apps/catyos-notepad.png"
    fi

    # License
    install -Dm 644 "$startdir/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Documentation
    install -Dm 644 "$startdir/README.md" \
        "$pkgdir/usr/share/doc/$pkgname/README.md"
}