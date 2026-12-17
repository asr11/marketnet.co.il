(function(wp){
  var el = wp.element.createElement;
  var InspectorControls = wp.blockEditor.InspectorControls;
  var PanelBody = wp.components.PanelBody;
  var TextControl = wp.components.TextControl;
  wp.blocks.registerBlockType('mn/live-status', {
    edit: function(props){
      return el(wp.element.Fragment, {},
        el(InspectorControls, {},
          el(PanelBody, { title: 'טקסט חיווי מוקד' },
            el(TextControl, { label: 'בשעות פעילות', value: props.attributes.openText || '', onChange: function(v){ props.setAttributes({ openText: v }); } }),
            el(TextControl, { label: 'מחוץ לשעות פעילות', value: props.attributes.closedText || '', onChange: function(v){ props.setAttributes({ closedText: v }); } })
          )
        ),
        el('div', { className: 'mn-editor-box' }, 'חיווי מוקד הזמנות חי — Asia/Jerusalem (072-3951709)')
      );
    },
    save: function(){ return null; }
  });
})(window.wp);
