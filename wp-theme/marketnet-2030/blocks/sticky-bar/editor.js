(function(wp){
  var el = wp.element.createElement;
  var InspectorControls = wp.blockEditor.InspectorControls;
  var PanelBody = wp.components.PanelBody;
  var TextControl = wp.components.TextControl;
  wp.blocks.registerBlockType('mn/sticky-bar', {
    edit: function(props){
      return el(wp.element.Fragment, {},
        el(InspectorControls, {},
          el(PanelBody, { title: 'תוויות סרגל נייד' },
            el(TextControl, { label: 'כפתור קטלוג', value: props.attributes.catalogLabel || '', onChange: function(v){ props.setAttributes({ catalogLabel: v }); } }),
            el(TextControl, { label: 'כפתור חיוג', value: props.attributes.callLabel || '', onChange: function(v){ props.setAttributes({ callLabel: v }); } }),
            el(TextControl, { label: 'כפתור הצעת מחיר', value: props.attributes.quoteLabel || '', onChange: function(v){ props.setAttributes({ quoteLabel: v }); } })
          )
        ),
        el('div', { className: 'mn-editor-box' }, 'סרגל פעולה מהיר לנייד (390px) — קטלוג · 072-3951709 · הצעת מחיר')
      );
    },
    save: function(){ return null; }
  });
})(window.wp);
